#!/bin/bash
# Script para generar el archivo .streamDeckPlugin para OpenDeck

set -e

PLUGIN_NAME="com.pablo.pomodoro.sdPlugin"
OUTPUT_FILE="com.pablo.pomodoro.streamDeckPlugin"

echo "Construyendo plugin para OpenDeck..."
echo "Plugin: ${PLUGIN_NAME}"
echo "Salida: ${OUTPUT_FILE}"

# Verificar que el plugin existe
if [ ! -d "${PLUGIN_NAME}" ]; then
    echo "Error: No se encuentra el directorio del plugin: ${PLUGIN_NAME}"
    exit 1
fi

# Asegurar que el script Python sea ejecutable
chmod +x "${PLUGIN_NAME}/plugin/main.py"

# Eliminar archivo anterior si existe
rm -f "${OUTPUT_FILE}"

# Crear el archivo ZIP (que es lo que es un .streamDeckPlugin)
# IMPORTANTE: El ZIP debe contener el directorio .sdPlugin completo,
# no solo su contenido. Esto es lo que OpenDeck espera.
echo "Creando archivo .streamDeckPlugin..."
zip -r "${OUTPUT_FILE}" "${PLUGIN_NAME}" -q

echo "✓ Plugin construido exitosamente: ${OUTPUT_FILE}"
echo ""
echo "Para instalar:"
echo "  1. Abre OpenDeck"
echo "  2. Ve a Configuración → Plugins"
echo "  3. Haz clic en 'Instalar plugin' o arrastra ${OUTPUT_FILE} a OpenDeck"
echo ""
echo "O instala manualmente descomprimiendo:"
echo "  unzip -q ${OUTPUT_FILE} -d ~/.local/share/opendeck/plugins/"
