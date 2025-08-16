#!/usr/bin/env python3
"""
Generate high-resolution 'retina' versions of selected terminal-style ASCII art outputs
Creates 2x and 4x resolution versions with enhanced clarity for display
"""

import os
import sys
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

def load_ascii_from_file(filepath: str) -> list:
    """Load ASCII art from text file"""
    with open(filepath, 'r', encoding='utf-8') as f:
        return [line.rstrip() for line in f.readlines()]

def get_retina_font(scale: int = 2):
    """Get appropriately sized font for retina rendering"""
    base_size = 14  # Base font size
    retina_size = base_size * scale
    
    # Try to load high-quality monospace fonts
    font_paths = [
        "/System/Library/Fonts/Monaco.ttf",  # macOS Monaco
        "/System/Library/Fonts/Menlo.ttf",   # macOS Menlo
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",  # Linux
        "C:\\Windows\\Fonts\\consola.ttf",  # Windows
    ]
    
    for font_path in font_paths:
        if os.path.exists(font_path):
            try:
                return ImageFont.truetype(font_path, retina_size)
            except:
                continue
    
    # Fallback to default if no fonts found
    return ImageFont.load_default()

def render_retina_ascii(lines: list, scale: int = 2, style: str = "terminal") -> Image:
    """
    Render ASCII art at retina resolution
    
    Args:
        lines: ASCII art lines
        scale: Resolution multiplier (2 = 2x retina, 4 = 4x super-retina)
        style: Color scheme ("terminal" or "matrix")
    """
    
    # Enhanced color schemes for crisp retina display
    color_schemes = {
        "terminal": {
            "bg": (0, 0, 0),           # Pure black
            "fg": (0, 255, 0),         # Bright green
            "accent": (0, 200, 0),     # Slightly darker green for variety
        },
        "matrix": {
            "bg": (0, 0, 0),           # Pure black
            "fg": (0, 255, 0),         # Matrix green
            "accent": (0, 180, 0),     # Matrix green shadow
        },
        "terminal_phosphor": {
            "bg": (0, 0, 0),           # Pure black
            "fg": (51, 255, 51),       # Phosphor green (P31)
            "accent": (41, 204, 41),   # Phosphor shadow
        },
        "terminal_amber": {
            "bg": (0, 0, 0),           # Pure black
            "fg": (255, 176, 0),       # Amber phosphor (P3)
            "accent": (204, 141, 0),   # Amber shadow
        }
    }
    
    colors = color_schemes.get(style, color_schemes["terminal"])
    
    # Calculate dimensions with retina scaling
    base_char_width = 10
    base_char_height = 16
    char_width = base_char_width * scale
    char_height = base_char_height * scale
    
    # Add padding for cleaner display
    padding = 40 * scale
    
    # Calculate image size
    max_line_length = max(len(line) for line in lines) if lines else 80
    img_width = (max_line_length * char_width) + (padding * 2)
    img_height = (len(lines) * char_height) + (padding * 2)
    
    # Create high-quality image with anti-aliasing
    img = Image.new('RGB', (img_width, img_height), colors["bg"])
    draw = ImageDraw.Draw(img)
    
    # Get retina-scaled font
    font = get_retina_font(scale)
    
    # Add subtle scanline effect for authentic terminal look
    if scale >= 2:
        for y in range(0, img_height, scale * 2):
            # Very subtle horizontal scanlines
            scanline_color = tuple(int(c * 0.05) for c in colors["fg"])
            draw.rectangle([0, y, img_width, y + 1], fill=scanline_color)
    
    # Render text with enhanced clarity
    for y, line in enumerate(lines):
        for x, char in enumerate(line):
            if char != ' ':
                char_x = padding + (x * char_width)
                char_y = padding + (y * char_height)
                
                # Add subtle glow effect for retina displays
                if scale >= 2:
                    # Draw glow shadow
                    glow_offset = scale // 2
                    for dx in [-glow_offset, 0, glow_offset]:
                        for dy in [-glow_offset, 0, glow_offset]:
                            if dx != 0 or dy != 0:
                                draw.text(
                                    (char_x + dx, char_y + dy), 
                                    char, 
                                    font=font, 
                                    fill=colors["accent"]
                                )
                
                # Draw main character
                draw.text((char_x, char_y), char, font=font, fill=colors["fg"])
    
    # Add subtle border for framing
    if scale >= 2:
        border_width = scale
        draw.rectangle(
            [border_width, border_width, img_width - border_width, img_height - border_width],
            outline=colors["accent"],
            width=border_width
        )
    
    return img

def main():
    """Generate retina versions of all terminal-style outputs"""
    
    # List of terminal-style outputs to process
    terminal_outputs = [
        ("test3_dada_collage", "terminal"),
        ("test5_raygun_magazine", "matrix"),
        ("test8_deconstructivist", "terminal"),
        ("test10_digital_brutalism", "terminal"),
    ]
    
    print("🎨 Generating retina versions of terminal-style outputs")
    print("=" * 50)
    
    for output_name, style in terminal_outputs:
        print(f"\n📝 Processing {output_name}...")
        
        input_file = f"outputs/{output_name}.txt"
        if not os.path.exists(input_file):
            print(f"   ⚠️  Skipping - {input_file} not found")
            continue
        
        lines = load_ascii_from_file(input_file)
        
        # Generate 2x retina version
        print("   Creating 2x retina version...")
        img_2x = render_retina_ascii(lines, scale=2, style=style)
        output_2x = f"outputs/{output_name}_retina_2x.png"
        img_2x.save(output_2x, optimize=True, quality=95)
        print(f"   ✅ Saved {output_2x} ({img_2x.width}x{img_2x.height}px)")
        
        # Generate 4x super-retina version
        print("   Creating 4x super-retina version...")
        img_4x = render_retina_ascii(lines, scale=4, style=style)
        output_4x = f"outputs/{output_name}_retina_4x.png"
        img_4x.save(output_4x, optimize=True, quality=95)
        print(f"   ✅ Saved {output_4x} ({img_4x.width}x{img_4x.height}px)")
        
        # Also generate alternate styles for variety
        if style == "terminal":
            # Generate phosphor version
            print("   Creating phosphor variant...")
            img_phosphor = render_retina_ascii(lines, scale=2, style="terminal_phosphor")
            output_phosphor = f"outputs/{output_name}_retina_2x_phosphor.png"
            img_phosphor.save(output_phosphor, optimize=True, quality=95)
            print(f"   ✅ Saved {output_phosphor}")
    
    print("\n🎉 Batch generation complete!")
    print("Check outputs/ folder for all retina versions")

if __name__ == "__main__":
    main()