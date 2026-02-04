# Script to generate PWA icons from SVG
# Run: pip install Pillow cairosvg
# Then: python generate_icons.py

import os

try:
    import cairosvg
    from PIL import Image
    from io import BytesIO
    
    SIZES = [72, 96, 128, 144, 152, 192, 384, 512]
    
    icons_dir = os.path.join(os.path.dirname(__file__), 'public', 'icons')
    svg_path = os.path.join(icons_dir, 'icon.svg')
    
    if not os.path.exists(svg_path):
        print("SVG icon not found!")
        exit(1)
    
    for size in SIZES:
        png_data = cairosvg.svg2png(url=svg_path, output_width=size, output_height=size)
        output_path = os.path.join(icons_dir, f'icon-{size}.png')
        
        with open(output_path, 'wb') as f:
            f.write(png_data)
        
        print(f"Generated: icon-{size}.png")
    
    print("\n✅ All icons generated successfully!")
    
except ImportError:
    print("Please install required packages:")
    print("pip install Pillow cairosvg")
