#!/usr/bin/env python3
"""
Script para generar un icono básico de pomodoro para el plugin
Requiere Pillow: pip install Pillow
"""
try:
    from PIL import Image, ImageDraw, ImageFont
    import os
    
    # Crear imagen de 72x72
    size = 72
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Dibujar un círculo rojo (tomate)
    margin = 8
    draw.ellipse(
        [margin, margin, size - margin, size - margin],
        fill=(220, 50, 50, 255),
        outline=(180, 30, 30, 255),
        width=2
    )
    
    # Dibujar una pequeña hoja verde en la parte superior
    leaf_points = [
        (size // 2, margin + 5),
        (size // 2 - 8, margin),
        (size // 2 + 8, margin),
    ]
    draw.polygon(leaf_points, fill=(50, 150, 50, 255))
    
    # Guardar
    output_path = os.path.join(os.path.dirname(__file__), 'pomodoro.png')
    img.save(output_path, 'PNG')
    print(f"Icono creado exitosamente: {output_path}")
    
except ImportError:
    print("Error: Pillow no está instalado. Instálalo con: pip install Pillow")
    print("O crea el icono manualmente y guárdalo como pomodoro.png")
except Exception as e:
    print(f"Error generando icono: {e}")
    print("Crea el icono manualmente y guárdalo como pomodoro.png")
