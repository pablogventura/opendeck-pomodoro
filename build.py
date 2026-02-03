#!/usr/bin/env python3
"""
Script para generar el archivo .streamDeckPlugin para OpenDeck
"""
import zipfile
import os
import sys
from pathlib import Path

PLUGIN_NAME = "com.pablo.pomodoro.sdPlugin"
OUTPUT_FILE = "com.pablo.pomodoro.streamDeckPlugin"

def main():
    print(f"Construyendo plugin: {PLUGIN_NAME} -> {OUTPUT_FILE}")
    
    # Verificar que el plugin existe
    if not os.path.exists(PLUGIN_NAME):
        print(f"Error: No se encuentra el directorio del plugin: {PLUGIN_NAME}")
        sys.exit(1)
    
    # Asegurar permisos ejecutables
    main_py = f"{PLUGIN_NAME}/plugin/main.py"
    if os.path.exists(main_py):
        os.chmod(main_py, 0o755)
        print(f"  Permisos ejecutables establecidos para {main_py}")
    
    # Eliminar archivo anterior si existe
    if os.path.exists(OUTPUT_FILE):
        os.remove(OUTPUT_FILE)
        print(f"  Archivo anterior eliminado")
    
    # Crear el archivo ZIP
    # IMPORTANTE: El ZIP debe contener el directorio .sdPlugin completo,
    # no solo su contenido. Esto es lo que OpenDeck espera.
    print("  Creando archivo .streamDeckPlugin...")
    with zipfile.ZipFile(OUTPUT_FILE, 'w', zipfile.ZIP_DEFLATED) as zipf:
        plugin_path = Path(PLUGIN_NAME)
        base_path = plugin_path.parent  # Directorio padre para incluir .sdPlugin en la ruta
        
        files_added = 0
        for file_path in sorted(plugin_path.rglob('*')):
            if file_path.is_file():
                # Incluir el directorio .sdPlugin en la ruta del archivo dentro del ZIP
                arcname = file_path.relative_to(base_path)
                zipf.write(file_path, arcname)
                files_added += 1
        
        print(f"  {files_added} archivos añadidos")
    
    file_size = os.path.getsize(OUTPUT_FILE)
    print(f"\n✓ Plugin construido exitosamente: {OUTPUT_FILE}")
    print(f"  Tamaño: {file_size:,} bytes ({file_size / 1024:.2f} KB)")
    print(f"\nPara instalar:")
    print(f"  1. Abre OpenDeck")
    print(f"  2. Ve a Configuración → Plugins")
    print(f"  3. Haz clic en 'Instalar plugin' o arrastra {OUTPUT_FILE} a OpenDeck")
    print(f"\nO instala manualmente:")
    print(f"  unzip -q {OUTPUT_FILE} -d ~/.local/share/opendeck/plugins/")

if __name__ == "__main__":
    main()
