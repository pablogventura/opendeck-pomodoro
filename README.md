# Plugin Pomodoro para OpenDeck

Plugin de OpenDeck que integra [pomodoro-shell-cli](https://pypi.org/project/pomodoro-shell-cli/) para controlar y mostrar el estado de GNOME Pomodoro directamente desde tu Stream Deck.

## Características

- 🍅 **Control completo**: Inicia, pausa, reanuda y detiene sesiones de Pomodoro
- ⏱️ **Visualización en tiempo real**: Muestra el tiempo restante actualizado cada segundo
- 🎯 **Estados visuales**: Diferentes iconos para Pomodoro, descanso corto y descanso largo
- 🔄 **Actualización automática**: El botón se actualiza automáticamente cuando cambia el estado

## Requisitos

- [OpenDeck](https://github.com/nekename/OpenDeck) instalado y funcionando
- [GNOME Pomodoro](https://gnomepomodoro.org/) instalado y ejecutándose
- [pomodoro-shell-cli](https://pypi.org/project/pomodoro-shell-cli/) instalado:

```bash
pipx install pomodoro-shell-cli
```

O con pip:

```bash
pip install pomodoro-shell-cli
```

- Python 3.10+ (generalmente ya está instalado en Linux)

## Instalación

### Opción 1: Instalar desde archivo .streamDeckPlugin (Recomendado)

1. Genera el archivo de distribución:

```bash
# Opción A: Usando el script bash
./build.sh

# Opción B: Usando el script Python
python3 build.py
```

2. Instala el plugin en OpenDeck:
   - Abre OpenDeck
   - Ve a **Configuración → Plugins**
   - Haz clic en **"Instalar plugin"** o arrastra el archivo `com.pablo.pomodoro.streamDeckPlugin` a OpenDeck
   - El plugin se instalará automáticamente

### Opción 2: Instalación manual desde directorio

1. Clona o descarga este repositorio:

```bash
git clone <url-del-repositorio>
cd opendeck-pomodoro
```

2. Haz el script ejecutable:

```bash
chmod +x com.pablo.pomodoro.sdPlugin/plugin/main.py
```

3. Copia la carpeta del plugin a la ubicación de plugins de OpenDeck:

**Linux:**
```bash
cp -r com.pablo.pomodoro.sdPlugin ~/.local/share/opendeck/plugins/
```

**Windows:**
```bash
xcopy /E /I com.pablo.pomodoro.sdPlugin %appdata%\opendeck\plugins\
```

**macOS:**
```bash
cp -r com.pablo.pomodoro.sdPlugin ~/Library/Application\ Support/opendeck/plugins/
```

4. Reinicia OpenDeck o recarga los plugins desde la configuración

5. Añade el botón "Pomodoro Control" a tu perfil desde el panel de acciones

## Uso

### Controles básicos

- **Presionar el botón**: 
  - Si el temporizador está detenido → Inicia un Pomodoro
  - Si está corriendo → Lo pausa
  - Si está pausado → Lo reanuda

### Visualización

El botón muestra diferentes estados:

- **🍅 25:00** - Pomodoro corriendo (con tiempo restante)
- **⏸ 15:23** - Temporizador pausado (con tiempo restante)
- **☕ 05:00** - Descanso corto corriendo
- **🌴 15:00** - Descanso largo corriendo
- **Pomodoro** - Temporizador detenido

## Comandos disponibles

El plugin utiliza los siguientes comandos de `pomodoro-shell-cli`:

- `pomodoro status` - Obtiene el estado actual
- `pomodoro start` - Inicia un Pomodoro
- `pomodoro pause` - Pausa el temporizador
- `pomodoro resume` - Reanuda el temporizador pausado
- `pomodoro stop` - Detiene el temporizador (no usado en este plugin)
- `pomodoro skip` - Salta al siguiente (no usado en este plugin)

## Solución de problemas

### El botón muestra "Error"

- Verifica que `pomodoro-shell-cli` esté instalado: `which pomodoro` o `pomodoro status`
- Asegúrate de que GNOME Pomodoro esté ejecutándose
- Revisa los logs de OpenDeck en `~/.local/share/opendeck/logs/`
- Revisa el log del plugin en `/tmp/opendeck-pomodoro.log`

### El tiempo no se actualiza

- Verifica que el plugin tenga permisos de ejecución: `chmod +x plugin/main.py`
- Revisa los logs para ver si hay errores
- Asegúrate de que Python 3.10+ esté disponible en el PATH

### El comando pomodoro no se encuentra

Asegúrate de que `pomodoro-shell-cli` esté instalado globalmente:

```bash
pipx install pomodoro-shell-cli
```

Si usas pip, asegúrate de que el directorio de scripts esté en tu PATH.

## Estructura del proyecto

```
opendeck-pomodoro/
├── com.pablo.pomodoro.sdPlugin/
│   ├── manifest.json          # Configuración del plugin
│   ├── plugin/
│   │   └── main.py            # Código principal del plugin
│   └── assets/
│       └── pomodoro.png       # Icono del plugin
├── README.md                  # Este archivo
└── requirements.txt           # Dependencias (opcional)
```

## Desarrollo

### Modificar el plugin

El código principal está en `com.pablo.pomodoro.sdPlugin/plugin/main.py`. 

Para probar cambios:

1. Modifica el código
2. Detén y elimina el plugin de OpenDeck
3. Copia la nueva versión
4. Reinicia OpenDeck

### Logs

Los logs del plugin se encuentran en:
- Plugin log: `/tmp/opendeck-pomodoro.log`
- OpenDeck logs:
  - Linux: `~/.local/share/opendeck/logs/`
  - Windows: `%appdata%\opendeck\logs\`
  - macOS: `~/Library/Logs/opendeck/`

## Licencia

GPL-3.0-or-later (igual que pomodoro-shell-cli)

## Autor

Pablo Ventura

## Agradecimientos

- [OpenDeck](https://github.com/nekename/OpenDeck) - Software Stream Deck para Linux
- [pomodoro-shell-cli](https://github.com/pablogventura/pomodoro-shell-cli) - CLI para GNOME Pomodoro
- [GNOME Pomodoro](https://gnomepomodoro.org/) - Aplicación de temporizador Pomodoro
