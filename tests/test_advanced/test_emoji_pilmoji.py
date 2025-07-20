#!/usr/bin/env python3
"""
Pilmoji emoji rendering test
Tests proper emoji-to-image functionality using the pilmoji library
"""

try:
    from pilmoji import Pilmoji
    from PIL import Image, ImageFont
    PILMOJI_AVAILABLE = True
except ImportError:
    PILMOJI_AVAILABLE = False
    print("Pilmoji not available. Install with: pip install pilmoji")
    exit(1)

import os

def render_emoji_with_pilmoji():
    """Render emoji to image using the pilmoji library"""
    
    # Test emoji text with WibWob characters
    emoji_text = """
WibWob Emoji Test! 🎨

Basic emoji: 🌈 💀 🧠 👁️ 🔥 ⚡ 🪩 😈 👹
Faces: 😀 😎 🤔 😍 🤯 🥳 😈 👽
Animals: 🐱 🦇 🐸 🦋 🐙 🦄 🐉
Symbols: ✨ 💫 🔮 ⚡ 🌟 💎 🔥
WibWob kaomoji: /ᐠ｡ꞈ｡ᐟ\\ つ◕‿◕つ
    """
    
    # Create retina-quality image - 6x original size for true retina resolution
    img_width = 3600   # 600 * 6 for retina quality
    img_height = 1800  # 300 * 6 for retina quality
    bg_color = (25, 0, 51)  # Dark purple
    text_color = (255, 255, 255)  # White
    
    with Image.new('RGB', (img_width, img_height), bg_color) as image:
        
        # Try to load high-quality font at retina size
        font = None
        font_size = 120  # 20 * 6 for crisp retina rendering
        
        font_paths = [
            "fonts/Wibwob-Mono-Reg.ttf",  # WibWob Mono first priority
            "/System/Library/Fonts/Helvetica.ttc",
            "/System/Library/Fonts/Arial.ttf", 
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "C:\\Windows\\Fonts\\arial.ttf"
        ]
        
        for font_path in font_paths:
            try:
                font = ImageFont.truetype(font_path, font_size)
                print(f"Using font: {font_path} at size {font_size}")
                break
            except:
                continue
        
        if font is None:
            print("No TrueType font found, using default")
            font = ImageFont.load_default()
        
        # Use Pilmoji with retina-quality parameters
        with Pilmoji(image, emoji_scale_factor=1.2, emoji_position_offset=(0, -2)) as pilmoji:
            pilmoji.text((60, 60), emoji_text.strip(), text_color, font)  # 10*6, 10*6
        
        # Save the image with retina-quality settings
        output_path = "outputs/emoji_pilmoji_test.png"
        os.makedirs("outputs", exist_ok=True)
        
        # Save with high DPI and quality settings for retina displays
        image.save(output_path, dpi=(300, 300), quality=95, optimize=True)
        print(f"Retina-quality emoji image saved to: {output_path}")
        print(f"Resolution: {img_width}x{img_height} at 300 DPI")
        
        return output_path

if __name__ == "__main__":
    if PILMOJI_AVAILABLE:
        render_emoji_with_pilmoji()
    else:
        print("Pilmoji required. Install with: pip install pilmoji")