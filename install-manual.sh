#!/bin/bash
# Instalación manual alternativa si OpenDeck tiene problemas con el .streamDeckPlugin

PLUGIN_NAME="com.pablo.pomodoro.sdPlugin"
PLUGIN_FILE="com.pablo.pomodoro.streamDeckPlugin"
OPENDECK_PLUGINS_DIR="${HOME}/.local/share/opendeck/plugins"

echo "Instalación manual del plugin Pomodoro para OpenDeck"
echo "=================================================="

# Verificar que el archivo existe
if [ ! -f "${PLUGIN_FILE}" ]; then
    echo "Error: No se encuentra ${PLUGIN_FILE}"
    echo "Ejecuta primero: ./build.sh o python3 build.py"
    exit 1
fi

# Crear directorio de plugins si no existe
mkdir -p "${OPENDECK_PLUGINS_DIR}"

# Extraer el plugin
echo "Extrayendo plugin..."
cd "${OPENDECK_PLUGINS_DIR}"
unzip -q -o "$(pwd)/${PLUGIN_FILE}" 2>/dev/null || {
    # Si unzip falla, usar Python
    echo "Usando Python para extraer..."
    python3 << PYEOF
import zipfile
import os
import sys

plugin_file = "${PLUGIN_FILE}"
target_dir = "${OPENDECK_PLUGINS_DIR}"

if not os.path.exists(plugin_file):
    print(f"Error: {plugin_file} no encontrado")
    sys.exit(1)

with zipfile.ZipFile(plugin_file, 'r') as zipf:
    zipf.extractall(target_dir)
    print("✓ Plugin extraído exitosamente")

# Asegurar permisos ejecutables
main_py = os.path.join(target_dir, "${PLUGIN_NAME}", "plugin", "main.py")
if os.path.exists(main_py):
    os.chmod(main_py, 0o755)
    print("✓ Permisos ejecutables establecidos")
PYEOF
}

echo ""
echo "✓ Plugin instalado en: ${OPENDECK_PLUGINS_DIR}/${PLUGIN_NAME}"
echo ""
echo "Próximos pasos:"
echo "  1. Reinicia OpenDeck o recarga los plugins desde la configuración"
echo "  2. Añade el botón 'Pomodoro Control' a tu perfil"
