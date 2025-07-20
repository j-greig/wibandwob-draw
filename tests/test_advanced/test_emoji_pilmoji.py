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
    
    # Create image
    img_width = 600
    img_height = 300
    bg_color = (25, 0, 51)  # Dark purple
    text_color = (255, 255, 255)  # White
    
    with Image.new('RGB', (img_width, img_height), bg_color) as image:
        
        # Try to load a font
        try:
            font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 20)
        except:
            try:
                font = ImageFont.load_default()
            except:
                font = None
        
        # Use Pilmoji to render text with emoji
        with Pilmoji(image) as pilmoji:
            pilmoji.text((10, 10), emoji_text.strip(), text_color, font)
        
        # Save the image
        output_path = "outputs/emoji_pilmoji_test.png"
        os.makedirs("outputs", exist_ok=True)
        image.save(output_path)
        print(f"Emoji image with pilmoji saved to: {output_path}")
        
        return output_path

if __name__ == "__main__":
    if PILMOJI_AVAILABLE:
        render_emoji_with_pilmoji()
    else:
        print("Pilmoji required. Install with: pip install pilmoji")