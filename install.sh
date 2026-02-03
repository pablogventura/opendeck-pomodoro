#!/bin/bash
# Script de instalación del plugin Pomodoro para OpenDeck

set -e

PLUGIN_NAME="com.pablo.pomodoro.sdPlugin"
PLUGIN_DIR="$(cd "$(dirname "$0")" && pwd)/${PLUGIN_NAME}"

# Detectar sistema operativo
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    OPENDECK_PLUGINS_DIR="${HOME}/.local/share/opendeck/plugins"
elif [[ "$OSTYPE" == "darwin"* ]]; then
    OPENDECK_PLUGINS_DIR="${HOME}/Library/Application Support/opendeck/plugins"
elif [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    OPENDECK_PLUGINS_DIR="${APPDATA}/opendeck/plugins"
else
    echo "Sistema operativo no soportado: $OSTYPE"
    exit 1
fi

echo "Instalando plugin Pomodoro para OpenDeck..."
echo "Plugin: ${PLUGIN_DIR}"
echo "Destino: ${OPENDECK_PLUGINS_DIR}"

# Verificar que el plugin existe
if [ ! -d "${PLUGIN_DIR}" ]; then
    echo "Error: No se encuentra el directorio del plugin: ${PLUGIN_DIR}"
    exit 1
fi

# Crear directorio de plugins si no existe
mkdir -p "${OPENDECK_PLUGINS_DIR}"

# Verificar que pomodoro-shell-cli esté instalado
if ! command -v pomodoro &> /dev/null; then
    echo "Advertencia: pomodoro-shell-cli no está instalado."
    echo "Instálalo con: pipx install pomodoro-shell-cli"
    echo "O con: pip install pomodoro-shell-cli"
    read -p "¿Continuar de todas formas? (s/N): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Ss]$ ]]; then
        exit 1
    fi
fi

# Copiar plugin
echo "Copiando plugin..."
cp -r "${PLUGIN_DIR}" "${OPENDECK_PLUGINS_DIR}/"

# Hacer el script ejecutable
chmod +x "${OPENDECK_PLUGINS_DIR}/${PLUGIN_NAME}/plugin/main.py"

echo "✓ Plugin instalado exitosamente!"
echo ""
echo "Próximos pasos:"
echo "1. Reinicia OpenDeck o recarga los plugins desde la configuración"
echo "2. Añade el botón 'Pomodoro Control' a tu perfil"
echo ""
echo "Para desinstalar, ejecuta:"
echo "  rm -rf '${OPENDECK_PLUGINS_DIR}/${PLUGIN_NAME}'"
