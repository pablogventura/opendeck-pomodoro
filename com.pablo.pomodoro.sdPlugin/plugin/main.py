#!/usr/bin/env python3
"""
Plugin de OpenDeck para controlar GNOME Pomodoro usando pomodoro-shell-cli

Este plugin se comunica con OpenDeck usando stdin/stdout (protocolo estándar de Stream Deck)
y ejecuta comandos de pomodoro-shell-cli para controlar GNOME Pomodoro.
"""
import json
import logging
import subprocess
import sys
import threading
import time
import re
from typing import Optional

# Configurar logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('/tmp/opendeck-pomodoro.log'),
        logging.StreamHandler(sys.stderr)
    ]
)
logger = logging.getLogger("pomodoro")

# Variables globales
current_context: Optional[str] = None
update_thread: Optional[threading.Thread] = None
running = False


def ejecutar_comando(comando: str) -> tuple[str, int]:
    """Ejecuta un comando de pomodoro-shell-cli y retorna la salida y código de salida"""
    try:
        resultado = subprocess.run(
            ["pomodoro", comando],
            capture_output=True,
            text=True,
            timeout=5
        )
        return resultado.stdout.strip(), resultado.returncode
    except subprocess.TimeoutExpired:
        logger.error(f"Timeout ejecutando: pomodoro {comando}")
        return "", 1
    except FileNotFoundError:
        logger.error("pomodoro-shell-cli no está instalado. Instálalo con: pipx install pomodoro-shell-cli")
        return "", 1
    except Exception as e:
        logger.error(f"Error ejecutando pomodoro {comando}: {e}")
        return "", 1


def obtener_estado() -> dict:
    """Obtiene el estado actual del pomodoro parseando la salida de pomodoro status"""
    salida, codigo = ejecutar_comando("status")
    
    if codigo != 0 or not salida:
        return {
            "estado": "error",
            "tiempo_restante": "00:00",
            "tipo": "unknown"
        }
    
    estado_info = {
        "estado": "stopped",
        "tiempo_restante": "00:00",
        "tipo": "unknown"
    }
    
    salida_lower = salida.lower()
    
    # Detectar tipo de sesión
    if "pomodoro" in salida_lower:
        estado_info["tipo"] = "pomodoro"
    elif "short break" in salida_lower or "shortbreak" in salida_lower:
        estado_info["tipo"] = "short_break"
    elif "long break" in salida_lower or "longbreak" in salida_lower:
        estado_info["tipo"] = "long_break"
    
    # Detectar estado
    if "running" in salida_lower or "active" in salida_lower:
        estado_info["estado"] = "running"
    elif "paused" in salida_lower:
        estado_info["estado"] = "paused"
    elif "stopped" in salida_lower or "idle" in salida_lower:
        estado_info["estado"] = "stopped"
    elif ":" in salida:  # Si hay formato de tiempo, probablemente está corriendo
        estado_info["estado"] = "running"
    
    # Extraer tiempo restante (formato MM:SS)
    tiempo_match = re.search(r'(\d{1,2}):(\d{2})', salida)
    if tiempo_match:
        estado_info["tiempo_restante"] = tiempo_match.group(0)
    
    return estado_info


def enviar_comando(comando: str, params: Optional[dict] = None):
    """Envía un comando al servidor (OpenAction API / Stream Deck SDK compatible)"""
    mensaje = {"event": comando}
    if params:
        mensaje.update(params)
    
    mensaje_json = json.dumps(mensaje)
    sys.stdout.write(mensaje_json + "\n")
    sys.stdout.flush()
    logger.debug(f"Enviado: {mensaje_json}")


def actualizar_titulo(context: str):
    """Actualiza el título del botón con el estado actual"""
    estado = obtener_estado()
    
    # Crear título basado en el estado
    if estado["estado"] == "error":
        titulo = "Error"
    elif estado["estado"] == "stopped":
        titulo = "Pomodoro"
    elif estado["estado"] == "paused":
        titulo = f"⏸ {estado['tiempo_restante']}"
    elif estado["estado"] == "running":
        tipo_emoji = {
            "pomodoro": "🍅",
            "short_break": "☕",
            "long_break": "🌴"
        }
        emoji = tipo_emoji.get(estado["tipo"], "⏱")
        titulo = f"{emoji} {estado['tiempo_restante']}"
    else:
        titulo = estado.get("tiempo_restante", "00:00")
    
    enviar_comando("setTitle", {
        "context": context,
        "title": titulo
    })


def actualizar_estado_periodico():
    """Actualiza el estado periódicamente mientras el plugin está activo"""
    global running, current_context
    
    while running and current_context:
        try:
            actualizar_titulo(current_context)
            time.sleep(1)  # Actualizar cada segundo
        except Exception as e:
            logger.error(f"Error en actualización periódica: {e}")
            time.sleep(5)


def iniciar_actualizacion(context: str):
    """Inicia el hilo de actualización periódica"""
    global update_thread, running, current_context
    
    current_context = context
    if not running:
        running = True
        update_thread = threading.Thread(target=actualizar_estado_periodico, daemon=True)
        update_thread.start()


def detener_actualizacion():
    """Detiene el hilo de actualización periódica"""
    global running
    running = False


def manejar_evento(evento: dict):
    """Maneja los eventos recibidos del servidor (OpenAction API / Stream Deck SDK)"""
    tipo_evento = evento.get("event")
    contexto = evento.get("context")
    
    logger.debug(f"Evento recibido: {tipo_evento}, contexto: {contexto}")
    
    if tipo_evento == "keyDown":
        estado = obtener_estado()
        
        if estado["estado"] == "stopped" or estado["estado"] == "error":
            ejecutar_comando("start")
            logger.info("Pomodoro iniciado")
        elif estado["estado"] == "running":
            ejecutar_comando("pause")
            logger.info("Pomodoro pausado")
        elif estado["estado"] == "paused":
            ejecutar_comando("resume")
            logger.info("Pomodoro reanudado")
        
        actualizar_titulo(contexto)
        
    elif tipo_evento == "willAppear":
        iniciar_actualizacion(contexto)
        actualizar_titulo(contexto)
        logger.info("Plugin iniciado")
        
    elif tipo_evento == "willDisappear":
        detener_actualizacion()
        logger.info("Plugin detenido")
    
    # Manejar otros eventos comunes (opcional, para mejor compatibilidad)
    elif tipo_evento == "keyUp":
        # No hacer nada al soltar, pero registrarlo
        logger.debug("Botón soltado")
    
    elif tipo_evento == "propertyInspectorDidAppear":
        logger.debug("Inspector de propiedades abierto")
    
    elif tipo_evento == "propertyInspectorDidDisappear":
        logger.debug("Inspector de propiedades cerrado")


def main():
    """Función principal del plugin"""
    # Parsear argumentos
    port = None
    plugin_uuid = None
    register_event = None
    
    i = 1
    while i < len(sys.argv):
        if sys.argv[i] == "-port" and i + 1 < len(sys.argv):
            port = sys.argv[i + 1]
            i += 2
        elif sys.argv[i] == "-pluginUUID" and i + 1 < len(sys.argv):
            plugin_uuid = sys.argv[i + 1]
            i += 2
        elif sys.argv[i] == "-registerEvent" and i + 1 < len(sys.argv):
            register_event = sys.argv[i + 1]
            i += 2
        elif sys.argv[i] == "-info" and i + 1 < len(sys.argv):
            i += 2
        else:
            i += 1
    
    logger.info(f"Plugin iniciado - Puerto: {port}, UUID: {plugin_uuid}")
    
    # Registrar el plugin (compatible con Stream Deck SDK y OpenAction API)
    if register_event and plugin_uuid:
        enviar_comando(register_event, {"uuid": plugin_uuid})
    
    # Bucle principal: leer eventos del servidor (stdin/stdout compatible)
    try:
        for linea in sys.stdin:
            linea = linea.strip()
            if not linea:
                continue
            
            try:
                evento = json.loads(linea)
                manejar_evento(evento)
            except json.JSONDecodeError as e:
                logger.error(f"Error parseando JSON: {e} - Línea: {linea}")
            except Exception as e:
                logger.error(f"Error manejando evento: {e}")
                
    except KeyboardInterrupt:
        logger.info("Plugin detenido por el usuario")
    finally:
        detener_actualizacion()


if __name__ == "__main__":
    main()
