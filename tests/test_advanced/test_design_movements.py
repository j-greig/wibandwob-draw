#!/usr/bin/env python3
"""
Advanced Design Movement Test Suite: 10 Graphic Design History Experiments
Testing WibWob Draw capabilities through historical design movement lens
"""

import typer
import os
import math
import random
from asciimatics.screen import Screen
from asciimatics.scene import Scene
from asciimatics.effects import Print
from asciimatics.renderers import StaticRenderer, FigletText, Box
from time import sleep
import re
try:
    from PIL import Image, ImageDraw, ImageFont
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False

app = typer.Typer()

def load_primer(name: str) -> list:
    """Load ASCII primer from symlinked primers folder, filtering out markdown headers"""
    primer_path = f"../../primers/{name}.txt"
    try:
        with open(primer_path, 'r') as f:
            lines = []
            for line in f.readlines():
                stripped = line.rstrip()
                # Skip markdown headers (# to #####) - they're internal creative instructions
                if stripped.startswith('#'):
                    continue
                lines.append(stripped)
            return lines
    except FileNotFoundError:
        return [f"[primer {name} not found]"]

def export_canvas_to_file(screen, filename: str):
    """Export current screen content to text file"""
    output_path = f"outputs/{filename}"
    with open(output_path, 'w') as f:
        for y in range(screen.height):
            line = ""
            for x in range(screen.width):
                char_data = screen.get_from(x, y)
                if char_data:
                    char = chr(char_data[0]) if char_data[0] > 0 else ' '
                    line += char
                else:
                    line += ' '
            f.write(line.rstrip() + '\n')
    print(f"Canvas exported to {output_path}")

def export_canvas_to_image(screen, filename: str, style="terminal"):
    """Export current screen content to PNG image"""
    if not PIL_AVAILABLE:
        print("PIL/Pillow not available - skipping image export")
        return
    
    # Get screen content as text
    lines = []
    for y in range(screen.height):
        line = ""
        for x in range(screen.width):
            char_data = screen.get_from(x, y)
            if char_data:
                char = chr(char_data[0]) if char_data[0] > 0 else ' '
                line += char
            else:
                line += ' '
        lines.append(line.rstrip())
    
    # Calculate image dimensions
    char_width = 8  # pixels per character
    char_height = 12  # pixels per character
    img_width = max(len(line) for line in lines) * char_width
    img_height = len(lines) * char_height
    
    # Color schemes
    color_schemes = {
        "terminal": {"bg": (0, 0, 0), "fg": (0, 255, 0)},      # Green on black
        "classic": {"bg": (255, 255, 255), "fg": (0, 0, 0)},   # Black on white
        "paper": {"bg": (255, 248, 220), "fg": (0, 0, 0)},     # Black on cream
        "matrix": {"bg": (0, 0, 0), "fg": (0, 255, 0)},        # Matrix style
    }
    
    colors = color_schemes.get(style, color_schemes["terminal"])
    
    # Create image
    img = Image.new('RGB', (img_width, img_height), colors["bg"])
    draw = ImageDraw.Draw(img)
    
    # Try to use monospace font, fallback to default
    try:
        # Common monospace fonts across platforms
        font_paths = [
            "/System/Library/Fonts/Monaco.ttf",  # macOS
            "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",  # Linux
            "C:\\Windows\\Fonts\\consola.ttf",  # Windows
        ]
        font = None
        for font_path in font_paths:
            if os.path.exists(font_path):
                font = ImageFont.truetype(font_path, 10)
                break
        if font is None:
            font = ImageFont.load_default()
    except:
        font = ImageFont.load_default()
    
    # Draw text
    for y, line in enumerate(lines):
        draw.text((0, y * char_height), line, font=font, fill=colors["fg"])
    
    # Save image
    output_path = f"outputs/{filename.replace('.txt', '.png')}"
    img.save(output_path)
    print(f"Canvas image exported to {output_path}")

def place_primer_at(screen, primer_lines: list, x: int, y: int):
    """Place primer at specific position on screen"""
    for i, line in enumerate(primer_lines):
        if y + i < screen.height:
            for j, char in enumerate(line):
                if x + j < screen.width and char != ' ':
                    screen.print_at(char, x + j, y + i)

def test1_19th_century_calligram(screen):
    """Test 1: 19th Century Calligram - Text forming visual shapes"""
    screen.clear()
    screen.print_at("Test 1: 19th Century Calligram Movement", 2, 2)
    
    # Load calligram primers
    reality_caligram = load_primer("reality-caligram")
    taste_shapes = load_primer("taste-shapes")
    
    # Place reality caligram in spiral pattern
    center_x, center_y = 40, 12
    for i, line in enumerate(reality_caligram):
        angle = i * 0.3
        spiral_x = int(center_x + (i * 0.8) * math.cos(angle))
        spiral_y = int(center_y + (i * 0.4) * math.sin(angle))
        if 0 <= spiral_x < screen.width - len(line) and 0 <= spiral_y < screen.height:
            screen.print_at(line, spiral_x, spiral_y)
    
    # Place taste-shapes as curved text element
    place_primer_at(screen, taste_shapes, 5, 15)
    
    screen.print_at("Calligram: Text as visual poetry - words forming meaning through shape", 2, screen.height - 2)
    screen.refresh()
    sleep(3)
    export_canvas_to_file(screen, "test1_calligram_movement.txt")
    export_canvas_to_image(screen, "test1_calligram_movement.txt", "paper")

def test2_swiss_modernist_grid(screen):
    """Test 2: Swiss Modernist Grid System - Clean geometric layout"""
    screen.clear()
    screen.print_at("Test 2: Swiss Modernist Grid (1950s)", 2, 2)
    
    # Load structured primers
    msdos_display = load_primer("msdos-multi-artwork-display")
    wireframe_iso = load_primer("wireframe-isometric")
    
    # Create strict grid system - Swiss style
    grid_unit = 8
    
    # Place msdos display in primary grid position
    place_primer_at(screen, msdos_display[:20], 10, 5)  # Truncate for grid fit
    
    # Place wireframe in secondary grid positions
    place_primer_at(screen, wireframe_iso, 60, 8)
    place_primer_at(screen, wireframe_iso, 60, 18)
    
    # Add modernist typography element
    figlet = FigletText("GRID", font="small")
    figlet_lines = str(figlet).split('\\n')
    place_primer_at(screen, figlet_lines, 10, 25)
    
    screen.print_at("Swiss Modernism: Mathematical precision, clean typography, structured layout", 2, screen.height - 2)
    screen.refresh()
    sleep(3)
    export_canvas_to_file(screen, "test2_swiss_modernist.txt")
    export_canvas_to_image(screen, "test2_swiss_modernist.txt", "classic")

def test3_dada_collage(screen):
    """Test 3: Dada Collage - Chaos and anti-rational composition"""
    screen.clear()
    screen.print_at("Test 3: Dada Collage Movement (1920s)", 2, 2)
    
    # Load chaotic primers
    chaos_order = load_primer("chaos-vs-order")
    scramble_cat = load_primer("scramble-the-cat")
    
    # Random scatter placement - pure Dada chaos
    random.seed(42)  # Reproducible chaos
    
    # Scatter chaos-order elements randomly
    for _ in range(8):
        rand_x = random.randint(5, screen.width - 30)
        rand_y = random.randint(5, screen.height - 15)
        place_primer_at(screen, chaos_order[:10], rand_x, rand_y)
    
    # Scatter scrambled cats at random angles (conceptually)
    for _ in range(5):
        rand_x = random.randint(10, screen.width - 20)
        rand_y = random.randint(8, screen.height - 12)
        place_primer_at(screen, scramble_cat, rand_x, rand_y)
    
    # Add anti-rational text
    screen.print_at("ANTI", 15, 10)
    screen.print_at("ART", 55, 18)
    screen.print_at("RATIONAL", 25, 22)
    
    screen.print_at("Dada: Anti-rational, chance operations, rejection of logic and reason", 2, screen.height - 2)
    screen.refresh()
    sleep(3)
    export_canvas_to_file(screen, "test3_dada_collage.txt")
    export_canvas_to_image(screen, "test3_dada_collage.txt", "terminal")

def test4_bauhaus_constructivism(screen):
    """Test 4: Bauhaus Constructivism - Geometric functionality"""
    screen.clear()
    screen.print_at("Test 4: Bauhaus Constructivism (1920s)", 2, 2)
    
    # Load geometric primers
    skeletal_syntax = load_primer("skeletal-syntax-tree")
    geometric_3d = load_primer("3d1")
    
    # Angular repetition patterns - Bauhaus style
    # Create diagonal construction
    for i in range(5):
        offset_x = i * 12
        offset_y = i * 4
        place_primer_at(screen, skeletal_syntax[:8], 10 + offset_x, 6 + offset_y)
    
    # Place 3D geometric elements in constructivist arrangement
    place_primer_at(screen, geometric_3d, 5, 15)
    place_primer_at(screen, geometric_3d, 45, 10)
    place_primer_at(screen, geometric_3d, 25, 20)
    
    # Add functional typography
    figlet = FigletText("FORM", font="small")
    figlet_lines = str(figlet).split('\\n')
    place_primer_at(screen, figlet_lines, 60, 20)
    
    screen.print_at("Bauhaus: Form follows function, geometric abstraction, industrial design", 2, screen.height - 2)
    screen.refresh()
    sleep(3)
    export_canvas_to_file(screen, "test4_bauhaus_constructivism.txt")
    export_canvas_to_image(screen, "test4_bauhaus_constructivism.txt", "classic")

def test5_raygun_magazine(screen):
    """Test 5: Raygun Magazine - 1990s chaotic typography explosion"""
    screen.clear()
    screen.print_at("Test 5: Raygun Magazine Style (1990s)", 2, 2)
    
    # Load explosive primers
    monster_emoji = load_primer("monster-emoji")
    techno_optimo = load_primer("techno-optimo")
    
    # Overlapping type explosion - David Carson style
    # Layer multiple elements with intentional chaos
    place_primer_at(screen, monster_emoji, 20, 8)
    place_primer_at(screen, techno_optimo, 35, 12)
    place_primer_at(screen, monster_emoji, 50, 6)
    
    # Add distorted typography
    figlet_large = FigletText("NOISE", font="slant")
    figlet_lines = str(figlet_large).split('\\n')
    place_primer_at(screen, figlet_lines, 5, 18)
    
    # Overlay more chaos
    place_primer_at(screen, techno_optimo[:8], 60, 15)
    
    # Add Raygun-style scattered text
    screen.print_at("BREAK", 70, 8)
    screen.print_at("THE", 75, 12)
    screen.print_at("RULES", 72, 16)
    
    screen.print_at("Raygun: Deconstructed typography, overlapping chaos, anti-grid rebellion", 2, screen.height - 2)
    screen.refresh()
    sleep(3)
    export_canvas_to_file(screen, "test5_raygun_magazine.txt")
    export_canvas_to_image(screen, "test5_raygun_magazine.txt", "matrix")

def test6_early_2000s_web(screen):
    """Test 6: Early 2000s Web Design - Tables and frames everywhere"""
    screen.clear()
    screen.print_at("Test 6: Early 2000s Web Design", 2, 2)
    
    # Load structured primers
    msdos_display = load_primer("msdos-multi-artwork-display")
    flatmare = load_primer("flatmare")
    
    # Create nested frame layout with borders
    # Main container
    for x in range(8, 72):
        screen.print_at("-", x, 5)
        screen.print_at("-", x, 25)
    for y in range(6, 25):
        screen.print_at("|", 8, y)
        screen.print_at("|", 72, y)
    
    # Nested frames inside
    for x in range(12, 35):
        screen.print_at("-", x, 8)
        screen.print_at("-", x, 15)
    for y in range(9, 15):
        screen.print_at("|", 12, y)
        screen.print_at("|", 35, y)
    
    # Place content in frames
    place_primer_at(screen, msdos_display[:6], 13, 9)
    place_primer_at(screen, flatmare, 40, 10)
    
    # Add typical 2000s web elements
    screen.print_at("WELCOME TO MY HOMEPAGE", 15, 6)
    screen.print_at("Last updated: 01/01/2000", 45, 23)
    screen.print_at("Counter: 000001 visitors", 10, 23)
    
    screen.print_at("Early Web: Table layouts, nested frames, GIF animations, visitor counters", 2, screen.height - 2)
    screen.refresh()
    sleep(3)
    export_canvas_to_file(screen, "test6_early_2000s_web.txt")
    export_canvas_to_image(screen, "test6_early_2000s_web.txt", "classic")

def test7_memphis_design(screen):
    """Test 7: Memphis Design - 1980s postmodern patterns"""
    screen.clear()
    screen.print_at("Test 7: Memphis Design Movement (1980s)", 2, 2)
    
    # Load colorful/chaotic primers
    synth_faces = load_primer("synth-faces")
    rainbow_horror = load_primer("rainbow-horror")
    
    # Irregular geometric patterns - Memphis style
    # Create squiggly, irregular placement
    patterns = [
        (15, 8), (35, 6), (55, 10),
        (20, 15), (45, 18), (10, 20),
        (60, 22), (30, 25)
    ]
    
    # Alternate between primers in Memphis style
    for i, (x, y) in enumerate(patterns):
        if i % 2 == 0:
            place_primer_at(screen, synth_faces[:6], x, y)
        else:
            place_primer_at(screen, rainbow_horror[:4], x, y)
    
    # Add Memphis-style geometric elements
    screen.print_at("◆◇◆◇◆", 25, 12)
    screen.print_at("▲△▲△▲", 50, 16)
    screen.print_at("●○●○●", 12, 18)
    
    # Memphis typography
    figlet = FigletText("80s", font="small")
    figlet_lines = str(figlet).split('\\n')
    place_primer_at(screen, figlet_lines, 65, 8)
    
    screen.print_at("Memphis: Postmodern patterns, bright colors, geometric chaos, anti-functional", 2, screen.height - 2)
    screen.refresh()
    sleep(3)
    export_canvas_to_file(screen, "test7_memphis_design.txt")
    export_canvas_to_image(screen, "test7_memphis_design.txt", "paper")

def test8_deconstructivist(screen):
    """Test 8: Deconstructivist - 1980s fragmented architecture"""
    screen.clear()
    screen.print_at("Test 8: Deconstructivist Movement (1980s)", 2, 2)
    
    # Load fragmentation primers
    consciousness_frag = load_primer("consiousness-fragmentation")
    syntax_skeletal = load_primer("syntax-skeletal")
    
    # Broken grid system - intentional disruption
    # Fragment the consciousness primer
    for i, line in enumerate(consciousness_frag[:15]):
        # Intentionally broken placement
        offset_x = (i * 3) % 20
        offset_y = i + 6
        if offset_y < screen.height - 5:
            # Fragment the line itself
            if len(line) > 10:
                frag1 = line[:len(line)//2]
                frag2 = line[len(line)//2:]
                screen.print_at(frag1, 15 + offset_x, offset_y)
                screen.print_at(frag2, 45 + offset_x, offset_y + 2)
            else:
                screen.print_at(line, 30 + offset_x, offset_y)
    
    # Add skeletal syntax in broken arrangement
    place_primer_at(screen, syntax_skeletal[:8], 5, 15)
    place_primer_at(screen, syntax_skeletal[8:], 55, 10)
    
    # Deconstructed typography
    screen.print_at("FRA", 10, 8)
    screen.print_at("GM", 40, 12)
    screen.print_at("ENT", 65, 18)
    screen.print_at("ED", 20, 22)
    
    screen.print_at("Deconstructivism: Fragmentation, non-linear narrative, architectural disruption", 2, screen.height - 2)
    screen.refresh()
    sleep(3)
    export_canvas_to_file(screen, "test8_deconstructivist.txt")
    export_canvas_to_image(screen, "test8_deconstructivist.txt", "terminal")

def test9_zine_punk_aesthetic(screen):
    """Test 9: Zine/Punk Aesthetic - 1970s DIY rough edges"""
    screen.clear()
    screen.print_at("Test 9: Zine/Punk Aesthetic (1970s)", 2, 2)
    
    # Load DIY/rough primers
    monster_summoning = load_primer("monster-hands-up-summoning")
    graveyard_flow = load_primer("graveyard-emoji-flow")
    
    # Hand-drawn rough edges effect
    # Create rough border
    border_chars = ["*", "#", "X", "+", "~"]
    for x in range(10, 70, 3):
        char = border_chars[x % len(border_chars)]
        screen.print_at(char, x, 6)
        screen.print_at(char, x, 24)
    
    for y in range(7, 24, 2):
        char = border_chars[y % len(border_chars)]
        screen.print_at(char, 10, y)
        screen.print_at(char, 69, y)
    
    # Place punk content
    place_primer_at(screen, monster_summoning, 15, 10)
    place_primer_at(screen, graveyard_flow, 45, 15)
    
    # Punk typography - rough and cut-out style
    punk_text = ["DESTROY", "CREATE", "RESIST"]
    for i, text in enumerate(punk_text):
        screen.print_at(text, 12 + i * 20, 8 + i * 3)
    
    # Add cut-and-paste aesthetic
    screen.print_at("CUT->PASTE->REPEAT", 25, 22)
    
    screen.print_at("Punk Zine: DIY aesthetics, rough photocopied textures, anti-establishment", 2, screen.height - 2)
    screen.refresh()
    sleep(3)
    export_canvas_to_file(screen, "test9_zine_punk.txt")
    export_canvas_to_image(screen, "test9_zine_punk.txt", "classic")

def test10_digital_brutalism(screen):
    """Test 10: Digital Brutalism - 2010s raw web aesthetic"""
    screen.clear()
    screen.print_at("Test 10: Digital Brutalism (2010s)", 2, 2)
    
    # Load harsh geometric primers
    symbient = load_primer("symbient")
    mechs = load_primer("mechs")
    
    # Harsh overlapping geometric blocks
    # Create brutal concrete-like blocks
    block_positions = [
        (12, 6, 25, 12),   # x, y, width, height
        (20, 10, 30, 8),
        (35, 8, 20, 15),
        (8, 18, 35, 6)
    ]
    
    # Fill blocks with harsh characters
    for x, y, w, h in block_positions:
        for by in range(y, y + h):
            if by < screen.height:
                block_line = "█" * min(w, screen.width - x)
                screen.print_at(block_line, x, by)
    
    # Overlay content on blocks
    place_primer_at(screen, symbient[:8], 15, 8)
    place_primer_at(screen, mechs[:6], 40, 12)
    
    # Brutal typography
    figlet = FigletText("RAW", font="block")
    figlet_lines = str(figlet).split('\\n')
    for i, line in enumerate(figlet_lines[:4]):
        if 20 + i < screen.height:
            screen.print_at(line, 10, 20 + i)
    
    # Add brutalist web elements
    screen.print_at("<WEBSITE>", 55, 18)
    screen.print_at("</DESIGN>", 55, 20)
    
    screen.print_at("Digital Brutalism: Raw HTML, harsh geometry, anti-beauty, function over form", 2, screen.height - 2)
    screen.refresh()
    sleep(3)
    export_canvas_to_file(screen, "test10_digital_brutalism.txt")
    export_canvas_to_image(screen, "test10_digital_brutalism.txt", "terminal")

@app.command()
def test(test_number: int = typer.Argument(None, help="Test number (1-10) or leave empty for interactive mode")):
    """Run a specific design movement test"""
    
    tests = [
        test1_19th_century_calligram,
        test2_swiss_modernist_grid,
        test3_dada_collage,
        test4_bauhaus_constructivism,
        test5_raygun_magazine,
        test6_early_2000s_web,
        test7_memphis_design,
        test8_deconstructivist,
        test9_zine_punk_aesthetic,
        test10_digital_brutalism
    ]
    
    if test_number:
        if 1 <= test_number <= 10:
            Screen.wrapper(tests[test_number - 1])
        else:
            typer.echo("Invalid test number. Use 1-10.")
    else:
        # Interactive mode
        typer.echo("Advanced Design Movement Test Suite")
        typer.echo("=" * 50)
        typer.echo("\\nAvailable tests:")
        movements = [
            "19th Century Calligram",
            "Swiss Modernist Grid", 
            "Dada Collage",
            "Bauhaus Constructivism",
            "Raygun Magazine",
            "Early 2000s Web Design",
            "Memphis Design",
            "Deconstructivist",
            "Zine/Punk Aesthetic",
            "Digital Brutalism"
        ]
        
        for i, movement in enumerate(movements, 1):
            typer.echo(f"{i:2d}. {movement}")
        
        typer.echo("\\nType 'quit' to exit")
        
        while True:
            command = typer.prompt("\\nEnter test number (1-10)")
            
            if command.lower() == 'quit':
                break
                
            if command.isdigit():
                test_num = int(command)
                if 1 <= test_num <= 10:
                    Screen.wrapper(tests[test_num - 1])
                else:
                    typer.echo("Invalid test number. Use 1-10.")
            else:
                typer.echo("Enter a test number (1-10) or 'quit'.")

@app.command()
def demo():
    """Run all design movement tests in sequence"""
    typer.echo("Running Complete Design Movement Demo...")
    
    tests = [
        ("19th Century Calligram", test1_19th_century_calligram),
        ("Swiss Modernist Grid", test2_swiss_modernist_grid),
        ("Dada Collage", test3_dada_collage),
        ("Bauhaus Constructivism", test4_bauhaus_constructivism),
        ("Raygun Magazine", test5_raygun_magazine),
        ("Early 2000s Web", test6_early_2000s_web),
        ("Memphis Design", test7_memphis_design),
        ("Deconstructivist", test8_deconstructivist),
        ("Zine/Punk Aesthetic", test9_zine_punk_aesthetic),
        ("Digital Brutalism", test10_digital_brutalism)
    ]
    
    for name, test_func in tests:
        typer.echo(f"\\n{name}...")
        sleep(1)
        Screen.wrapper(test_func)
    
    typer.echo("\\nComplete design movement demo finished! Check outputs/ folder for all exports.")

if __name__ == "__main__":
    app()