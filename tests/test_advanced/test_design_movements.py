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
    """Test 2: Authentic Swiss Modernist Grid - Mathematical precision with cube layout"""
    screen.clear()
    screen.print_at("Test 2: Swiss Modernist Grid (1950s)", 2, 2)
    
    # Define strict 8x8 grid system - true Swiss style
    grid_unit = 8
    
    # Create geometric cube structure using ASCII blocks
    def draw_cube(x, y, size=3):
        """Draw a simple geometric cube"""
        for i in range(size):
            for j in range(size):
                screen.print_at("█", x + j, y + i)
    
    def draw_outline_box(x, y, w, h):
        """Draw clean outline box"""
        # Top and bottom
        for i in range(w):
            screen.print_at("─", x + i, y)
            screen.print_at("─", x + i, y + h - 1)
        # Sides
        for i in range(h):
            screen.print_at("│", x, y + i)
            screen.print_at("│", x + w - 1, y + i)
        # Corners
        screen.print_at("┌", x, y)
        screen.print_at("┐", x + w - 1, y)
        screen.print_at("└", x, y + h - 1)
        screen.print_at("┘", x + w - 1, y + h - 1)
    
    # Primary cube grid - 3x3 arrangement
    cube_positions = [
        (8, 6), (20, 6), (32, 6),      # Top row
        (8, 12), (20, 12), (32, 12),   # Middle row  
        (8, 18), (20, 18), (32, 18)    # Bottom row
    ]
    
    for x, y in cube_positions:
        draw_cube(x, y, 3)
    
    # Clean typography hierarchy - Swiss style
    # Main header - sans-serif style
    figlet_swiss = FigletText("SWISS", font="banner")
    swiss_lines = str(figlet_swiss).split('\n')
    for i, line in enumerate(swiss_lines):
        if 4 + i < screen.height - 5:
            screen.print_at(line, 45, 4 + i)
    
    # Secondary text blocks
    figlet_form = FigletText("FORM", font="small")
    form_lines = str(figlet_form).split('\n')
    for i, line in enumerate(form_lines):
        if 12 + i < screen.height - 5:
            screen.print_at(line, 55, 12 + i)
    
    figlet_func = FigletText("FUNCTION", font="mini")
    func_lines = str(figlet_func).split('\n')
    for i, line in enumerate(func_lines):
        if 18 + i < screen.height - 5:
            screen.print_at(line, 45, 18 + i)
    
    # Grid structure with clean lines
    draw_outline_box(44, 3, 30, 20)  # Main text container
    
    # Mathematical precision - add measurements and ratios
    screen.print_at("8:13", 5, 5)    # Golden ratio reference
    screen.print_at("1:1.618", 15, 5)
    screen.print_at("√2", 25, 5)
    screen.print_at("√3", 35, 5)
    
    # Swiss design principles as clean text blocks
    principles = [
        "CLARITY", "OBJECTIVITY", "FUNCTIONALITY", 
        "UNIVERSALITY", "RATIONALITY", "SIMPLICITY",
        "ASYMMETRY", "FLUSH LEFT", "SANS SERIF",
        "HIERARCHY"
    ]
    
    # Place principles in organized grid
    principle_x = 78
    for i, principle in enumerate(principles):
        y_pos = 5 + (i * 2)
        if y_pos < screen.height - 5:
            screen.print_at(principle, principle_x, y_pos)
    
    # Add clean geometric elements
    # Horizontal lines for structure
    for x in range(5, 40):
        screen.print_at("─", x, 10)
        screen.print_at("─", x, 16)
        screen.print_at("─", x, 22)
    
    # Vertical dividers
    for y in range(6, 23):
        screen.print_at("│", 14, y)
        screen.print_at("│", 26, y)
        screen.print_at("│", 38, y)
    
    # Typography specimens in different weights
    screen.print_at("Helvetica Regular", 5, 25)
    screen.print_at("Helvetica Bold", 5, 26)
    screen.print_at("Helvetica Light", 5, 27)
    screen.print_at("Univers 55", 30, 25)
    screen.print_at("Univers 65", 30, 26)
    screen.print_at("Akzidenz-Grotesk", 30, 27)
    
    # Add grid measurements
    screen.print_at("GRID: 8x8", 78, 25)
    screen.print_at("MARGIN: 1:2", 78, 26)
    screen.print_at("COLUMN: 1:1", 78, 27)
    
    screen.print_at("Swiss Modernism: Mathematical precision, asymmetric grid, objective typography", 2, screen.height - 2)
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
    figlet_lines = str(figlet).split('\n')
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
    figlet_lines = str(figlet_large).split('\n')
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
    """Test 6: Early Web Era - Mosaic browser with authentic 1990s web design"""
    screen.clear()
    screen.print_at("Test 6: Early Web Era (1993-2000)", 2, 2)
    
    # Draw Mosaic browser window frame
    def draw_browser_frame():
        # Title bar
        for x in range(5, 85):
            screen.print_at("═", x, 4)
        screen.print_at("╔", 5, 4)
        screen.print_at("╗", 84, 4)
        screen.print_at("║ NCSA Mosaic - Welcome to the World Wide Web", 6, 5)
        for x in range(5, 85):
            screen.print_at("─", x, 6)
        
        # Browser sides
        for y in range(5, 30):
            screen.print_at("║", 5, y)
            screen.print_at("║", 84, y)
        
        # Bottom
        for x in range(5, 85):
            screen.print_at("═", x, 29)
        screen.print_at("╚", 5, 29)
        screen.print_at("╝", 84, 29)
        
        # URL bar
        screen.print_at("Location: http://www.coolsite.com/index.html", 7, 7)
        for x in range(6, 83):
            screen.print_at("─", x, 8)
    
    draw_browser_frame()
    
    # Classic HTML table layout
    def draw_table_cell(x, y, w, h, content):
        # Table borders
        for i in range(w):
            screen.print_at("─", x + i, y)
            screen.print_at("─", x + i, y + h - 1)
        for i in range(h):
            screen.print_at("│", x, y + i)
            screen.print_at("│", x + w - 1, y + i)
        # Content
        for i, line in enumerate(content):
            if i < h - 2:
                screen.print_at(line[:w-2], x + 1, y + 1 + i)
    
    # Main table layout (classic 3-column)
    # Header table
    draw_table_cell(7, 9, 76, 3, ["*** WELCOME TO DAVE'S AWESOME HOMEPAGE ***"])
    
    # Navigation table
    nav_content = [
        "HOME | ABOUT | LINKS | GUESTBOOK | EMAIL"
    ]
    draw_table_cell(7, 12, 76, 2, nav_content)
    
    # Left column - navigation
    left_nav = [
        "COOL LINKS:",
        "• Yahoo!",
        "• AltaVista", 
        "• GeoCities",
        "• Hotmail",
        "• ICQ Chat",
        "",
        "WEBRINGS:",
        "← Prev Ring Next →"
    ]
    draw_table_cell(7, 14, 20, 12, left_nav)
    
    # Main content area
    main_content = [
        "WELCOME TO MY SITE!",
        "",
        "This page is best viewed in",
        "Netscape Navigator 4.0+",
        "at 800x600 resolution.",
        "",
        "NEW! Added blinking text!",
        "Check out my GIF collection",
        "",
        "Under construction...",
        "⚠ PARENTAL ADVISORY ⚠"
    ]
    draw_table_cell(27, 14, 40, 12, main_content)
    
    # Right sidebar
    right_content = [
        "STATS:",
        "Visitors: 42",
        "Since: 3/15/99",
        "",
        "SIGN MY",
        "GUESTBOOK!",
        "",
        "AWARDS:",
        "★ Cool Site",
        "★ Hot Page",
        "★ Web Award"
    ]
    draw_table_cell(67, 14, 16, 12, right_content)
    
    # Bottom status/footer
    footer_content = ["Last updated: March 15, 1999 | Made with Notepad | ©1999"]
    draw_table_cell(7, 26, 76, 2, footer_content)
    
    # Add authentic early web elements scattered around
    # Animated GIF placeholders
    screen.print_at("[FLAME.GIF]", 45, 10)
    screen.print_at("[NEW!]", 35, 15)
    screen.print_at("[BLINK]", 30, 20)
    screen.print_at("[CONSTRUCTION.GIF]", 30, 23)
    
    # Early web typography effects
    screen.print_at("✦ ✧ ✦ ✧ ✦", 20, 11)
    screen.print_at("▓▒░ COOL ░▒▓", 55, 11)
    
    # Classic web counter
    screen.print_at("You are visitor #000042", 7, 31)
    
    # Browser status elements
    screen.print_at("Loading... 28.8k modem", 7, 32)
    screen.print_at("♪ MIDI: song.mid playing", 45, 32)
    
    # Typical early web fonts and styling indicators
    early_web_elements = [
        "MARQUEE", "BLINK", "FONT SIZE=7", "BGCOLOR=#FF00FF",
        "TABLE BORDER=5", "CELLPADDING=10", "FRAMESET",
        "ANIMATED GIF", "MIDI MUSIC", "JAVA APPLET",
        "GUESTBOOK", "WEBRING", "HIT COUNTER", "UNDER CONSTRUCTION"
    ]
    
    # Place elements around the design
    element_x = 90
    for i, element in enumerate(early_web_elements):
        y_pos = 10 + i
        if y_pos < screen.height - 5:
            screen.print_at(element, element_x, y_pos)
    
    screen.print_at("Early Web: NCSA Mosaic, table layouts, animated GIFs, webrings, MIDI music", 2, screen.height - 2)
    screen.refresh()
    sleep(4)  # Longer to appreciate the nostalgia
    export_canvas_to_file(screen, "test6_early_2000s_web.txt")
    export_canvas_to_image(screen, "test6_early_2000s_web.txt", "retro")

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
    figlet_lines = str(figlet).split('\n')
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
    figlet_lines = str(figlet).split('\n')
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

def test11_gen_z_swiss_poster(screen):
    """Test 11: Gen Z Swiss Type Poster - Controlled chaos with chunky fonts"""
    screen.clear()
    screen.print_at("Test 11: Gen Z Swiss Type Poster (2020s)", 2, 2)
    
    # Gen Z Swiss typography explosion with 20+ fonts
    
    # HUGE anchor words - chunky display fonts (use debug spacing!)
    figlet_vibe = FigletText("VIBE", font="block")
    vibe_lines = str(figlet_vibe).split('\n')
    for i, line in enumerate(vibe_lines):
        if 5 + i < screen.height - 5:
            screen.print_at(line, 8, 5 + i)
    
    figlet_check = FigletText("CHECK", font="big")
    check_lines = str(figlet_check).split('\n') 
    for i, line in enumerate(check_lines):
        if 16 + i < screen.height - 5:  # Step down like debug script
            screen.print_at(line, 45, 16 + i)
    
    # Medium sized Gen Z slang - use smaller fonts and better spacing
    figlet_slay = FigletText("SLAY", font="small")  # Smaller font!
    slay_lines = str(figlet_slay).split('\n')
    for i, line in enumerate(slay_lines):
        if 27 + i < screen.height - 5:  # Step down pattern
            screen.print_at(line, 15, 27 + i)
    
    figlet_nocap = FigletText("no cap", font="mini")  # Even smaller!
    nocap_lines = str(figlet_nocap).split('\n')
    for i, line in enumerate(nocap_lines):
        if 32 + i < screen.height - 5:
            screen.print_at(line, 5, 32 + i)
    
    # Small accent fonts scattered
    figlet_periodt = FigletText("periodt", font="small")
    periodt_lines = str(figlet_periodt).split('\n')
    for i, line in enumerate(periodt_lines):
        if i < 2 and 22 + i < screen.height:
            screen.print_at(line, 60, 22 + i)
    
    figlet_giving = FigletText("it's giving", font="lean")
    giving_lines = str(figlet_giving).split('\n')
    for i, line in enumerate(giving_lines):
        if i < 3 and 6 + i < screen.height:
            screen.print_at(line, 55, 6 + i)
    
    # Tiny details with mini fonts
    figlet_mini1 = FigletText("@genZ_swiss", font="mini")
    mini1_lines = str(figlet_mini1).split('\n')
    for i, line in enumerate(mini1_lines):
        if 25 + i < screen.height:
            screen.print_at(line, 70, 25 + i)
    
    figlet_mini2 = FigletText("23:59", font="term")
    mini2_lines = str(figlet_mini2).split('\n')
    for i, line in enumerate(mini2_lines):
        if 15 + i < screen.height:
            screen.print_at(line, 2, 15 + i)
    
    # More chaotic elements with different fonts
    figlet_bestie = FigletText("bestie", font="shadow")
    bestie_lines = str(figlet_bestie).split('\n')
    for i, line in enumerate(bestie_lines):
        if i < 3 and 20 + i < screen.height:
            screen.print_at(line, 35, 20 + i)
    
    figlet_vibes = FigletText("vibes", font="bubble")
    vibes_lines = str(figlet_vibes).split('\n')
    for i, line in enumerate(vibes_lines):
        if i < 2 and 10 + i < screen.height:
            screen.print_at(line, 25, 10 + i)
    
    # Technical fonts for contrast
    figlet_swiss = FigletText("SWISS", font="digital")
    swiss_lines = str(figlet_swiss).split('\n')
    for i, line in enumerate(swiss_lines):
        if i < 2 and 24 + i < screen.height:
            screen.print_at(line, 15, 24 + i)
    
    figlet_but = FigletText("but make it", font="speed")
    but_lines = str(figlet_but).split('\n')
    for i, line in enumerate(but_lines):
        if i < 2 and 26 + i < screen.height:
            screen.print_at(line, 35, 26 + i)
    
    # Decorative chaos
    figlet_chaos = FigletText("CHAOS", font="graffiti")
    chaos_lines = str(figlet_chaos).split('\n')
    for i, line in enumerate(chaos_lines):
        if i < 3 and 4 + i < screen.height:
            screen.print_at(line, 30, 4 + i)
    
    # Strategic chaos - fewer figlets, better placement
    figlet_fire = FigletText("FIRE", font="small")  # Right side, small
    fire_lines = str(figlet_fire).split('\n')
    for i, line in enumerate(fire_lines):
        if 8 + i < screen.height - 5:
            screen.print_at(line, 70, 8 + i)
    
    figlet_sus = FigletText("SUS", font="mini")  # Left side, tiny
    sus_lines = str(figlet_sus).split('\n')
    for i, line in enumerate(sus_lines):
        if 35 + i < screen.height - 5:
            screen.print_at(line, 8, 35 + i)
    
    figlet_bet = FigletText("BET", font="small")  # Center-right
    bet_lines = str(figlet_bet).split('\n')
    for i, line in enumerate(bet_lines):
        if 38 + i < screen.height - 5:
            screen.print_at(line, 60, 38 + i)
    
    # Add some scattered symbols and numbers with better placement
    screen.print_at("✨", 22, 7)
    screen.print_at("💯", 52, 11)
    screen.print_at("🔥", 10, 13)
    screen.print_at("📱", 67, 9)
    screen.print_at("2024", 77, 18)
    screen.print_at("100%", 5, 20)
    screen.print_at("fr fr", 72, 14)
    screen.print_at("valid", 47, 22)
    
    # Place text elements with safe margins from bottom
    if screen.height > 25:
        screen.print_at("lowkey", 5, screen.height - 5)
        screen.print_at("highkey", 45, screen.height - 5)
        screen.print_at("no cap fr", 25, screen.height - 4)
        screen.print_at("it's giving chaos", 60, screen.height - 4)
    
    screen.print_at("Gen Z Swiss: Modernism meets TikTok - controlled chaos with chunky fonts", 2, screen.height - 2)
    screen.refresh()
    sleep(4)  # Longer sleep to appreciate the chaos
    export_canvas_to_file(screen, "test11_gen_z_swiss_poster.txt")
    export_canvas_to_image(screen, "test11_gen_z_swiss_poster.txt", "vibrant")

def test12_emojipixels_accurate(screen):
    """Test 12: Accurate EmojiPixels Recreation - Pixel-perfect static reproduction"""
    screen.clear()
    screen.print_at("Test 12: Accurate EmojiPixels Recreation", 2, 2)
    
    # Load the original emojipixels.txt for reference
    original_lines = []
    try:
        with open("../../emojipixels.txt", 'r') as f:
            original_lines = [line.rstrip() for line in f.readlines()]
    except FileNotFoundError:
        screen.print_at("Error: emojipixels.txt not found", 2, 4)
        screen.refresh()
        sleep(2)
        return
    
    # Calculate actual dimensions
    max_width = max(len(line) for line in original_lines) if original_lines else 0
    max_height = len(original_lines)
    
    # Create custom canvas to bypass Screen limitations
    # Initialize canvas as 2D array with spaces
    canvas = []
    for y in range(max_height + 10):  # Add padding
        canvas.append([' '] * (max_width + 10))
    
    # Add header info to custom canvas
    header_text = "Test 12: Accurate EmojiPixels Recreation"
    for i, char in enumerate(header_text):
        if i < len(canvas[2]):
            canvas[2][i + 2] = char
    
    dims_text = f"Original dimensions: {max_width} x {max_height} chars"
    for i, char in enumerate(dims_text):
        if i < len(canvas[3]):
            canvas[3][i + 2] = char
    
    # Render original content character-by-character to custom canvas
    for y, line in enumerate(original_lines):
        canvas_y = y + 4  # Offset for header
        if canvas_y < len(canvas):
            for x, char in enumerate(line):
                if x < len(canvas[canvas_y]):
                    canvas[canvas_y][x] = char
    
    # Add footer info
    footer_text = "Accurate recreation - full Unicode, complete 281x88 canvas"
    footer_y = min(len(canvas) - 2, max_height + 6)
    for i, char in enumerate(footer_text):
        if i < len(canvas[footer_y]):
            canvas[footer_y][i + 2] = char
    
    # Custom export function for our canvas
    def export_custom_canvas_to_file(canvas_2d, filename: str):
        """Export custom 2D canvas to text file"""
        output_path = f"outputs/{filename}"
        with open(output_path, 'w') as f:
            for row in canvas_2d:
                line = ''.join(row).rstrip()
                f.write(line + '\n')
        print(f"Custom canvas exported to {output_path}")
    
    # Display partial view on screen (what fits)
    screen.print_at(f"Rendering {max_width}x{max_height} canvas (showing preview)...", 2, 4)
    for y in range(min(10, len(canvas) - 5)):
        preview_line = ''.join(canvas[y + 5][:min(80, len(canvas[y + 5]))])
        if y + 6 < screen.height - 2:
            screen.print_at(preview_line[:screen.width - 2], 0, y + 6)
    
    screen.print_at("Full canvas exported to file (too large for screen)", 2, screen.height - 2)
    screen.refresh()
    sleep(5)
    
    # Export full custom canvas
    export_custom_canvas_to_file(canvas, "test12_emojipixels_accurate.txt")
    
    # Create mock screen object for image export
    class MockScreen:
        def __init__(self, canvas_2d):
            self.canvas = canvas_2d
            self.height = len(canvas_2d)
            self.width = max(len(row) for row in canvas_2d) if canvas_2d else 0
        
        def get_from(self, x, y):
            if 0 <= y < len(self.canvas) and 0 <= x < len(self.canvas[y]):
                char = self.canvas[y][x]
                if char != ' ':
                    return (ord(char), 7, 0, 0)  # ascii_code, fg, attr, bg
            return None
    
    # Export image using mock screen
    mock_screen = MockScreen(canvas)
    export_canvas_to_image(mock_screen, "test12_emojipixels_accurate.txt", "precise")

def test13_emojipixels_animated(screen):
    """Test 13: Animated EmojiPixels Recreation - Complex multi-layer ASCII animation"""
    screen.clear()
    screen.print_at("Test 13: Animated EmojiPixels (2025)", 2, 2)
    
    import random
    import time
    from asciimatics.effects import Effect
    
    # Load component data
    def load_art_primer(filename):
        """Load ASCII primer from art directory"""
        art_path = f"/Users/james/Repos/infinite-agentic-loop/claude-prompt-streamer/art/{filename}"
        try:
            with open(art_path, 'r') as f:
                return [line.rstrip() for line in f.readlines()]
        except FileNotFoundError:
            return [f"[{filename} not found]"]
    
    # Section 1: Rainbow emoji grid (top-left)
    def draw_emoji_grid(frame_num):
        grid_chars = ["🌈", "/ᐠ｡ꞈ｡ᐟ\\", "༼;´༎ຶ🌈👅۝༎ຶ🌈༽"]
        
        # Animate the grid pattern
        for y in range(4, 20):
            for x in range(5, 42):
                if (x + y + frame_num) % 3 == 0:
                    char_idx = (frame_num + x + y) % len(grid_chars)
                    if char_idx == 0:  # Rainbow
                        screen.print_at("🌈", x, y)
                    elif char_idx == 1:  # Cat face
                        screen.print_at("/ᐠ｡ꞈ｡ᐟ\\", x, y)
                    else:  # Weird face
                        screen.print_at("༼;´༎ຶ🌈👅۝༎ຶ🌈༽", x, y)
        
        # Draw table borders
        for x in range(4, 43):
            screen.print_at("─", x, 3)
            screen.print_at("─", x, 20)
        for y in range(4, 20):
            screen.print_at("│", 4, y)
            screen.print_at("│", 42, y)
        screen.print_at("┌", 4, 3)
        screen.print_at("┐", 42, 3)
        screen.print_at("└", 4, 20)
        screen.print_at("┘", 42, 20)
    
    # Section 2: Skull/brain pattern (top-right)
    def draw_skull_pattern(frame_num):
        # Central skull formation
        skull_positions = [
            (60, 7), (65, 7), (70, 7), (75, 7),
            (58, 9), (77, 9),
            (56, 11), (79, 11),
            (60, 13), (65, 13), (70, 13), (75, 13)
        ]
        
        # Animate skull pulsing
        for i, (x, y) in enumerate(skull_positions):
            if (frame_num + i) % 4 < 2:
                screen.print_at("💀", x, y)
        
        # Brain pattern in center
        brain_positions = [
            (62, 15), (67, 15), (72, 15),
            (64, 17), (69, 17),
            (66, 19)
        ]
        
        for i, (x, y) in enumerate(brain_positions):
            if (frame_num + i * 2) % 6 < 3:
                screen.print_at("🧠", x, y)
        
        # Rabbit inner pattern
        rabbit_positions = [(65, 16), (70, 16), (67, 18)]
        for x, y in rabbit_positions:
            screen.print_at("🐇", x, y)
    
    # Section 3: Bat nursery (bottom-center)
    def draw_bat_nursery(frame_num):
        # Fractal bat pattern
        bat_levels = [
            [(45, 25)],  # Root
            [(42, 27), (48, 27)],  # Level 1
            [(40, 29), (44, 29), (46, 29), (50, 29)],  # Level 2
            [(38, 31), (40, 31), (42, 31), (44, 31), (46, 31), (48, 31), (50, 31), (52, 31)]  # Level 3
        ]
        
        # Animate bat spawning
        max_level = min(len(bat_levels), (frame_num // 10) + 1)
        
        for level in range(max_level):
            for i, (x, y) in enumerate(bat_levels[level]):
                if (frame_num + level + i) % 8 < 6:
                    screen.print_at("🦇", x, y)
        
        # Labels
        screen.print_at("BAT-NURSERY", 40, 35)
        screen.print_at("SPAWN-BRAIN", 41, 36)
        if frame_num % 20 < 10:
            screen.print_at("💀MOTHER💀", 42, 37)
    
    # Section 4: Eye breeding matrix (bottom-right)
    def draw_eye_matrix(frame_num):
        # Grid of eyes
        eye_grid = []
        for y in range(25, 35):
            for x in range(60, 80, 4):
                eye_grid.append((x, y))
        
        # Animate blinking
        for i, (x, y) in enumerate(eye_grid):
            if (frame_num + i) % 12 < 8:
                screen.print_at("👁", x, y)
            else:
                screen.print_at("-", x, y)  # Closed eye
        
        # Labels
        screen.print_at("CHAOS LOVES ORDER", 65, 40)
        screen.print_at("BREEDING INFINITE HYBRID EYES", 58, 41)
    
    # Section 5: Temporal consciousness (bottom-left)
    def draw_temporal_boxes(frame_num):
        # Draw boxes with phase shifting
        boxes = [
            ("PAST", 8, 25, "♪♫♪"),
            ("NOW", 18, 25, "♥♥♥"),
            ("FUTURE", 28, 25, "♫♪♫♪")
        ]
        
        for i, (label, x, y, symbol) in enumerate(boxes):
            # Box borders
            for bx in range(x, x + 8):
                screen.print_at("─", bx, y)
                screen.print_at("─", bx, y + 4)
            for by in range(y + 1, y + 4):
                screen.print_at("│", x, by)
                screen.print_at("│", x + 7, by)
            
            # Labels and symbols
            screen.print_at(label, x + 1, y - 1)
            if (frame_num + i * 5) % 15 < 8:
                screen.print_at(symbol, x + 2, y + 2)
        
        # Happy faces around
        happy_positions = [(5, 30), (12, 30), (25, 30), (32, 30), (39, 30)]
        for i, (x, y) in enumerate(happy_positions):
            if (frame_num + i * 3) % 10 < 7:
                screen.print_at("つ◕‿◕つ", x, y)
    
    # Animation loop
    for frame in range(60):  # 60 frame animation
        screen.clear()
        screen.print_at("Test 12: Animated EmojiPixels (2025)", 2, 2)
        
        # Draw all sections
        draw_emoji_grid(frame)
        draw_skull_pattern(frame)
        draw_bat_nursery(frame)
        draw_eye_matrix(frame)
        draw_temporal_boxes(frame)
        
        # Progress indicator
        screen.print_at(f"Frame: {frame+1}/60", 2, screen.height - 3)
        
        screen.refresh()
        time.sleep(0.1)  # 10 FPS animation
    
    screen.print_at("EmojiPixels: Multi-layer animated ASCII art with emoji grids, fractals, and consciousness", 2, screen.height - 2)
    screen.refresh()
    sleep(3)
    export_canvas_to_file(screen, "test12_emojipixels_animated.txt")
    export_canvas_to_image(screen, "test12_emojipixels_animated.txt", "psychedelic")

@app.command()
def test(test_number: int = typer.Argument(None, help="Test number (1-13) or leave empty for interactive mode")):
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
        test10_digital_brutalism,
        test11_gen_z_swiss_poster,
        test12_emojipixels_accurate,
        test13_emojipixels_animated
    ]
    
    if test_number:
        if 1 <= test_number <= 13:
            Screen.wrapper(tests[test_number - 1])
        else:
            typer.echo("Invalid test number. Use 1-13.")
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
            "Digital Brutalism",
            "Gen Z Swiss Type Poster",
            "Accurate EmojiPixels",
            "Animated EmojiPixels"
        ]
        
        for i, movement in enumerate(movements, 1):
            typer.echo(f"{i:2d}. {movement}")
        
        typer.echo("\\nType 'quit' to exit")
        
        while True:
            command = typer.prompt("\\nEnter test number (1-13)")
            
            if command.lower() == 'quit':
                break
                
            if command.isdigit():
                test_num = int(command)
                if 1 <= test_num <= 13:
                    Screen.wrapper(tests[test_num - 1])
                else:
                    typer.echo("Invalid test number. Use 1-13.")
            else:
                typer.echo("Enter a test number (1-13) or 'quit'.")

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