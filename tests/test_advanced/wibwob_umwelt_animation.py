#!/usr/bin/env python3
"""
WibWob Umwelt Animation: Digital Mycorrhizal Networks
Medium-format ASCII cinema exploring consciousness transfer through fungal-digital hybrid networks

A 120-frame animation featuring Wib & Wob's dual umwelts bleeding across multiple substrate layers.
"""

import typer
import os
import math
import random
import time
from asciimatics.screen import Screen
from asciimatics.renderers import FigletText
from typing import Dict, List, Tuple, Optional
try:
    from PIL import Image, ImageDraw, ImageFont
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False

app = typer.Typer()

# Animation configuration
TOTAL_FRAMES = 150  # Extended for longer action scenes
FRAME_DELAY = 0.2   # 5 FPS - comfortable viewing pace

def load_primer(name: str) -> List[str]:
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
    print(f"Frame exported to {output_path}")

def export_canvas_to_image(screen, filename: str, style="psychedelic"):
    """Export current screen content to PNG image with enhanced color schemes"""
    if not PIL_AVAILABLE:
        print("PIL/Pillow not available - skipping image export")
        return
    
    # Enhanced color schemes for WibWob aesthetics
    color_schemes = {
        "psychedelic": {"bg": (25, 0, 51), "fg": (255, 0, 127)},      # Purple/pink neon
        "cybermycel": {"bg": (13, 42, 8), "fg": (0, 255, 127)},       # Dark green/cyan
        "consciousness": {"bg": (51, 25, 0), "fg": (255, 127, 0)},     # Orange/amber
        "digital_spore": {"bg": (0, 25, 51), "fg": (127, 255, 255)},   # Blue/cyan
        "hybrid_bleed": {"bg": (51, 0, 25), "fg": (255, 255, 127)},    # Red/yellow
    }
    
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
    char_width = 8
    char_height = 12
    img_width = max(len(line) for line in lines) * char_width if lines else 640
    img_height = len(lines) * char_height
    
    colors = color_schemes.get(style, color_schemes["psychedelic"])
    
    # Create image
    img = Image.new('RGB', (img_width, img_height), colors["bg"])
    draw = ImageDraw.Draw(img)
    
    # Font handling
    try:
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
    print(f"Frame image exported to {output_path}")

def place_primer_at(screen, primer_lines: List[str], x: int, y: int, alpha: float = 1.0):
    """Place primer at specific position with optional transparency effect"""
    for i, line in enumerate(primer_lines):
        if y + i < screen.height:
            for j, char in enumerate(line):
                if x + j < screen.width and char != ' ':
                    # Apply alpha transparency by probabilistic placement
                    if alpha >= 1.0 or random.random() < alpha:
                        screen.print_at(char, x + j, y + i)

def morph_primer_lines(primer_a: List[str], primer_b: List[str], morph_factor: float) -> List[str]:
    """Morph between two primers based on factor (0.0 = primer_a, 1.0 = primer_b)"""
    if not primer_a or not primer_b:
        return primer_a if primer_a else primer_b
    
    max_lines = max(len(primer_a), len(primer_b))
    morphed = []
    
    for i in range(max_lines):
        line_a = primer_a[i] if i < len(primer_a) else ""
        line_b = primer_b[i] if i < len(primer_b) else ""
        
        max_len = max(len(line_a), len(line_b))
        morphed_line = ""
        
        for j in range(max_len):
            char_a = line_a[j] if j < len(line_a) else ' '
            char_b = line_b[j] if j < len(line_b) else ' '
            
            # Use morph_factor to choose between characters
            morphed_line += char_b if random.random() < morph_factor else char_a
        
        morphed.append(morphed_line)
    
    return morphed

def apply_glitch_effect(primer_lines: List[str], intensity: float) -> List[str]:
    """Apply digital glitch effects to primer lines"""
    if intensity <= 0:
        return primer_lines
    
    glitch_chars = ['█', '▓', '▒', '░', '▄', '▀', '■', '□', '▪', '▫']
    glitched = []
    
    for line in primer_lines:
        glitched_line = ""
        for char in line:
            if char != ' ' and random.random() < intensity:
                glitched_line += random.choice(glitch_chars)
            else:
                glitched_line += char
        glitched.append(glitched_line)
    
    return glitched

class WibWobAnimationEngine:
    """Core animation engine for WibWob umwelt consciousness transfer"""
    
    def __init__(self):
        self.primers = {}
        self.frame = 0
        self.load_all_primers()
        
        # Animation state tracking
        self.scramble_positions = []
        self.spore_seeds = []
        self.consciousness_fragments = []
        
    def load_all_primers(self):
        """Load all primers for the animation"""
        
        # Consciousness Layer (Wib Domain - chaotic, organic)
        consciousness_primers = [
            "consiousness-fragmentation",
            "monster-recursion", 
            "monster-spore-dispersion-devil-seed",
            "scramble-the-cat",
            "graveyard-emoji-flow",
            "rainbow-horror",
            "chaos-vs-order"
        ]
        
        # Network Layer (Wob Domain - systematic, digital)
        network_primers = [
            "mycelial-networks",
            "skeletal-syntax-tree",
            "symbient",
            "step-sequencer-rebirth",
            "wireframe-isometric", 
            "techno-optimo",
            "mechs"
        ]
        
        # Hybrid Bleeding Zone (Wib+Wob collision)
        hybrid_primers = [
            "wibwob-cube-heads",
            "wibwob-portrait-1",
            "wibwob-portrait-2", 
            "wibwob-portrait-3",
            "wibwob-portrait-4-triangles",
            "monster-wibwob-eyes-bat-death",
            "wibwob-symbient-protest",
            "breeding-coupling-spawning",
            "emotional-constellation-grid"
        ]
        
        # Load all primers
        for category, primer_list in [
            ("consciousness", consciousness_primers),
            ("network", network_primers), 
            ("hybrid", hybrid_primers)
        ]:
            self.primers[category] = {}
            for primer_name in primer_list:
                self.primers[category][primer_name] = load_primer(primer_name)
        
        print(f"Loaded {sum(len(cat) for cat in self.primers.values())} primers across 3 categories")

    def render_figlet_scene_cut(self, screen, text: str, font: str, frame_progress: float, 
                               effect: str = "fade", center: bool = True):
        """Render large-scale figlet scene cuts with dramatic effects"""
        try:
            figlet = FigletText(text, font=font)
            figlet_lines = str(figlet).split('\n')
            
            if center:
                # Center the figlet text on screen
                start_y = max(0, (screen.height - len(figlet_lines)) // 2)
                start_x = max(0, (screen.width - max(len(line) for line in figlet_lines)) // 2)
            else:
                start_x, start_y = 5, 5
            
            if effect == "fade":
                # Progressive fade in/out
                alpha = min(1.0, frame_progress * 2) if frame_progress < 0.5 else min(1.0, (1.0 - frame_progress) * 2)
                for i, line in enumerate(figlet_lines):
                    if start_y + i < screen.height and random.random() < alpha:
                        place_primer_at(screen, [line], start_x, start_y + i)
                        
            elif effect == "dissolve":
                # Fragment dissolution effect
                dissolve_factor = frame_progress
                for i, line in enumerate(figlet_lines):
                    if start_y + i < screen.height:
                        fragmented_line = ""
                        for char in line:
                            if char != ' ' and random.random() < (1.0 - dissolve_factor):
                                fragmented_line += char
                            else:
                                fragmented_line += ' ' if random.random() < 0.7 else random.choice(['▓', '▒', '░'])
                        place_primer_at(screen, [fragmented_line], start_x, start_y + i)
                        
            elif effect == "glitch":
                # Digital glitch effect
                glitch_intensity = frame_progress * 0.5
                glitched_lines = apply_glitch_effect(figlet_lines, glitch_intensity)
                for i, line in enumerate(glitched_lines):
                    if start_y + i < screen.height:
                        place_primer_at(screen, [line], start_x, start_y + i)
                        
            elif effect == "split_recombine":
                # Split and recombine effect for fusion scenes
                if frame_progress < 0.3:
                    # Split phase
                    offset = int(frame_progress * 20)
                    for i, line in enumerate(figlet_lines):
                        if start_y + i < screen.height:
                            mid = len(line) // 2
                            left_part = line[:mid] + (' ' * offset)
                            right_part = (' ' * offset) + line[mid:]
                            place_primer_at(screen, [left_part], start_x - offset, start_y + i)
                            place_primer_at(screen, [right_part], start_x + offset, start_y + i)
                elif frame_progress < 0.7:
                    # Chaos phase
                    chaos_lines = apply_glitch_effect(figlet_lines, 0.6)
                    for i, line in enumerate(chaos_lines):
                        if start_y + i < screen.height:
                            place_primer_at(screen, [line], start_x, start_y + i)
                else:
                    # Recombine phase
                    for i, line in enumerate(figlet_lines):
                        if start_y + i < screen.height:
                            place_primer_at(screen, [line], start_x, start_y + i)
                            
        except Exception:
            # Fallback to simple text
            screen.print_at(text, start_x if not center else screen.width // 2 - len(text) // 2, 
                          start_y if not center else screen.height // 2)

    def render_moving_text(self, screen, text: str, frame: int, movement_type: str, 
                          start_pos: Tuple[int, int], speed: float = 1.0, 
                          color_effect: str = "normal"):
        """Render moving text with various animation patterns (adjusted for slower pacing)"""
        start_x, start_y = start_pos
        # Reduce all movement speeds by 50% to match new frame delay
        adjusted_speed = speed * 0.5
        
        if movement_type == "scroll_horizontal":
            # Horizontal scrolling text
            text_x = int(start_x + (frame * adjusted_speed) % (screen.width + len(text)))
            if text_x > screen.width:
                text_x = -(len(text))
            if 0 <= start_y < screen.height:
                screen.print_at(text[:screen.width - max(0, text_x)], max(0, text_x), start_y)
                
        elif movement_type == "scroll_vertical":
            # Vertical scrolling text
            text_y = int(start_y + (frame * adjusted_speed * 0.5) % (screen.height + 5))
            if text_y > screen.height:
                text_y = -2
            if 0 <= text_y < screen.height and start_x < screen.width:
                screen.print_at(text[:screen.width - start_x], start_x, text_y)
                
        elif movement_type == "slide_in":
            # Slide in from side
            progress = min(1.0, frame * adjusted_speed * 0.1)
            text_x = int(start_x + (screen.width - start_x) * (1.0 - progress))
            if 0 <= start_y < screen.height and text_x < screen.width:
                screen.print_at(text[:screen.width - text_x], text_x, start_y)
                
        elif movement_type == "diagonal_drift":
            # Diagonal drifting movement
            drift_x = int(start_x + frame * adjusted_speed * 0.3)
            drift_y = int(start_y + frame * adjusted_speed * 0.2)
            if 0 <= drift_y < screen.height and 0 <= drift_x < screen.width - len(text):
                screen.print_at(text, drift_x, drift_y)
                
        elif movement_type == "circular_track":
            # Circular tracking movement
            angle = frame * adjusted_speed * 0.1
            circle_x = int(start_x + 10 * math.cos(angle))
            circle_y = int(start_y + 5 * math.sin(angle))
            if 0 <= circle_y < screen.height and 0 <= circle_x < screen.width - len(text):
                screen.print_at(text, circle_x, circle_y)
                
        elif movement_type == "typewriter":
            # Typewriter effect
            chars_shown = min(len(text), int(frame * adjusted_speed * 0.5))
            if 0 <= start_y < screen.height and start_x < screen.width:
                screen.print_at(text[:chars_shown], start_x, start_y)

    def render_text_annotations(self, screen, frame: int, context: str):
        """Render context-aware narrative text annotations"""
        
        if context == "wib_emergence":
            if frame >= 5:
                self.render_moving_text(screen, "WIB UMWELT DETECTED", frame - 5, "slide_in", 
                                      (5, 20), speed=0.8)
            if frame >= 15:
                self.render_moving_text(screen, "CONSCIOUSNESS.EXE LOADING...", frame - 15, 
                                      "typewriter", (8, 22), speed=1.2)
                
        elif context == "wob_network":
            if frame >= 8:
                self.render_moving_text(screen, "WOB NETWORK PROTOCOLS ACTIVE", frame - 8, 
                                      "typewriter", (screen.width - 35, 25), speed=0.6)
            if frame >= 18:
                self.render_moving_text(screen, "SYSTEM BOOT: OK", frame - 18, "slide_in", 
                                      (screen.width - 20, 27), speed=1.0)
                
        elif context == "spore_infection":
            spore_count = min(9999, (frame - 30) * 47)
            self.render_moving_text(screen, f"SPORES: {spore_count}", frame, "scroll_vertical", 
                                  (2, screen.height - 10), speed=0.5)
            if frame >= 40:
                self.render_moving_text(screen, "BOUNDARIES DISSOLVING", frame - 40, 
                                      "scroll_horizontal", (0, screen.height // 2), speed=0.3)
                
        elif context == "scramble_tracking":
            if frame >= 45:
                self.render_moving_text(screen, "SCRAMBLE INFECTION VECTOR", frame - 45, 
                                      "circular_track", (screen.width // 2, screen.height // 2), speed=0.4)
                
        elif context == "identity_crisis":
            crisis_texts = ["WIB?", "WOB?", "WIB&WOB?", "???", "FUSION"]
            text_index = (frame // 3) % len(crisis_texts)
            self.render_moving_text(screen, crisis_texts[text_index], frame, "diagonal_drift", 
                                  (screen.width // 2 - 5, 15), speed=0.2)
            
        elif context == "symbient_emergence":
            if frame >= 70:
                self.render_moving_text(screen, "SYMBIENT EMERGENCE DETECTED", frame - 70, 
                                      "typewriter", (10, screen.height - 8), speed=0.8)
                
        elif context == "breeding_protocols":
            if frame >= 85:
                self.render_moving_text(screen, "BREEDING PROTOCOLS ENGAGED", frame - 85, 
                                      "scroll_horizontal", (0, screen.height - 6), speed=0.4)
                
        elif context == "synthesis_complete":
            if frame >= 95:
                self.render_moving_text(screen, "MYCELIAL CONSCIOUSNESS: ONLINE", frame - 95, 
                                      "scroll_horizontal", (0, screen.height - 4), speed=0.2)
            if frame >= 105:
                integration = min(100, (frame - 105) * 5)
                self.render_moving_text(screen, f"UMWELT INTEGRATION: {integration}%", frame - 105, 
                                      "typewriter", (10, screen.height - 2), speed=0.6)
                
        elif context == "eternal_recursion":
            if frame >= 115:
                self.render_moving_text(screen, "ETERNAL RECURSION INITIATED", frame - 115, 
                                      "slide_in", (screen.width // 2 - 13, screen.height // 2), speed=1.5)

    def render_emoji_patterns(self, screen, frame: int, pattern_type: str, 
                            region: str = "full", intensity: float = 1.0):
        """Render rich emoji pattern systems with animation"""
        
        # Define emoji collections by theme
        wibwob_kaomoji = ["つ◕‿◕‿⚆༽つ", "つ⚆‿◕‿◕༽つ", "/ᐠ｡ꞈ｡ᐟ\\"]
        consciousness_emoji = ["🧠", "👁️", "🌈", "◡", "◠", "◉"]
        hellscape_emoji = ["🔥", "😈", "👹", "💀", "⚡", "🌋", "🩸"]
        fusion_emoji = ["⚡", "🪩", "🌋", "🩸", "💫", "✨", "🔮"]
        synthesis_emoji = ["🌈", "💀", "🧠", "🪩", "👁️", "◉", "○"]
        
        # Define regions
        if region == "full":
            start_x, end_x = 0, screen.width
            start_y, end_y = 3, screen.height - 3
        elif region == "floor":
            start_x, end_x = 0, screen.width
            start_y, end_y = screen.height - 5, screen.height
        elif region == "walls":
            # Left and right columns
            start_x, end_x = 0, screen.width
            start_y, end_y = 3, screen.height - 3
        else:  # "center"
            start_x, end_x = screen.width // 4, 3 * screen.width // 4
            start_y, end_y = screen.height // 4, 3 * screen.height // 4
        
        if pattern_type == "organic_consciousness":
            # Flowing consciousness patterns
            for y in range(start_y, end_y):
                for x in range(start_x, end_x, 2):
                    wave = math.sin((x + frame) * 0.1) + math.cos((y + frame) * 0.05)
                    if wave > (0.3 - intensity * 0.2):
                        emoji = random.choice(consciousness_emoji)
                        screen.print_at(emoji, x, y)
                        
        elif pattern_type == "hellscape_fire":
            # Flickering hellscape with animated fire
            for y in range(start_y, end_y):
                for x in range(start_x, end_x, 2):
                    # Flickering fire effect - 70% fire, 30% empty
                    if (frame + x + y) % 5 < int(3.5 * intensity):
                        if (x + y + frame) % 8 < 5:  # Fire density
                            screen.print_at("🔥", x, y)
                        elif (x + y + frame) % 12 < 2:  # Demons occasionally
                            demon = random.choice(["😈", "👹"])
                            screen.print_at(demon, x, y)
                        elif (x + y + frame) % 15 < 1:  # Skulls rarely
                            screen.print_at("💀", x, y)
                            
        elif pattern_type == "fusion_chaos":
            # Chaotic fusion energy patterns
            for y in range(start_y, end_y):
                for x in range(start_x, end_x, 2):
                    chaos_factor = math.sin((x + y + frame) * 0.2) * intensity
                    if chaos_factor > 0.2:
                        emoji = random.choice(fusion_emoji)
                        # Add movement to fusion patterns
                        offset_x = int(math.sin((frame + x) * 0.1) * 2)
                        offset_y = int(math.cos((frame + y) * 0.1) * 1)
                        final_x = x + offset_x
                        final_y = y + offset_y
                        if start_x <= final_x < end_x and start_y <= final_y < end_y:
                            screen.print_at(emoji, final_x, final_y)
                            
        elif pattern_type == "wibwob_invasion":
            # Wib & Wob kaomoji invasion with Scramble cats
            for y in range(start_y, end_y):
                for x in range(start_x, end_x, 3):  # Wider spacing for kaomoji
                    # 75% density invasion
                    if (frame + x * 3 + y * 7) % 20 < int(15 * intensity):
                        kaomoji = random.choice(wibwob_kaomoji)
                        screen.print_at(kaomoji, x, y)
                        
        elif pattern_type == "synthesis_complete":
            # Final synthesis - rainbow + skull + brain + disco
            rainbow_cycle = ["🌈", "🟨", "🟧", "🟪", "🟦", "🟩", "🟥"]
            for y in range(start_y, end_y):
                for x in range(start_x, end_x, 2):
                    # Create flowing rainbow background
                    rainbow_index = (frame + x + y) % len(rainbow_cycle)
                    if (x + y + frame) % 4 < 3:  # 75% rainbow coverage
                        screen.print_at(rainbow_cycle[rainbow_index], x, y)
                    
                    # Overlay synthesis symbols
                    if (x + y + frame) % 12 < 2:  # Brains
                        screen.print_at("🧠", x, y)
                    elif (x + y + frame) % 15 < 1:  # Skulls
                        screen.print_at("💀", x, y)
                    elif (x + y + frame) % 18 < 1:  # Disco balls
                        screen.print_at("🪩", x, y)
        
        # Add walls pattern if region is "walls"
        if region == "walls":
            # Left wall
            for y in range(start_y, end_y):
                if pattern_type == "hellscape_fire":
                    if (frame + y) % 3 < 2:
                        screen.print_at("🔥", 0, y)
                elif pattern_type == "synthesis_complete":
                    wall_char = random.choice(synthesis_emoji)
                    if (frame + y) % 4 < 3:
                        screen.print_at(wall_char, 0, y)
            
            # Right wall  
            for y in range(start_y, end_y):
                if pattern_type == "hellscape_fire":
                    if (frame + y) % 3 < 2:
                        screen.print_at("🔥", screen.width - 1, y)
                elif pattern_type == "synthesis_complete":
                    wall_char = random.choice(synthesis_emoji)
                    if (frame + y) % 4 < 3:
                        screen.print_at(wall_char, screen.width - 1, y)

    def render_closeup_scene(self, screen, primer_lines: List[str], frame: int, 
                           closeup_type: str = "organic_texture", scale: float = 2.0):
        """Render intimate closeup scenes with detailed primer textures"""
        
        if closeup_type == "organic_texture":
            # Focus on organic details - show larger sections with breathing animation
            breathe_factor = 1.0 + 0.1 * math.sin(frame * 0.2)
            
            # Select a detailed section of the primer
            section_start = max(0, len(primer_lines) // 3)
            section_end = min(len(primer_lines), section_start + int(screen.height * 0.7))
            closeup_section = primer_lines[section_start:section_end]
            
            # Render enlarged with breathing effect
            for i, line in enumerate(closeup_section):
                if i < screen.height - 5:
                    # Create "zoom" effect by spacing characters
                    spaced_line = ""
                    for char in line[:screen.width // 2]:
                        if char != ' ':
                            spaced_line += char + " "
                        else:
                            spaced_line += "  "
                    
                    # Apply breathing offset
                    offset_x = int(2 + breathe_factor)
                    offset_y = int(5 + i + breathe_factor * 0.5)
                    
                    if 0 <= offset_y < screen.height:
                        screen.print_at(spaced_line[:screen.width - offset_x], offset_x, offset_y)
                        
        elif closeup_type == "neural_network":
            # Focus on network connection details with pulsing
            pulse = math.sin(frame * 0.3)
            connection_chars = ["═", "║", "╬", "╱", "╲", "◉", "○", "●"]
            
            # Create a closeup network pattern
            for y in range(5, screen.height - 5):
                for x in range(10, screen.width - 10, 3):
                    if (x + y + frame) % 7 == 0:
                        char_index = int((pulse + 1) * len(connection_chars) / 2) % len(connection_chars)
                        screen.print_at(connection_chars[char_index], x, y)
                        
        elif closeup_type == "consciousness_flow":
            # Flowing consciousness patterns with detailed streaming
            for y in range(screen.height):
                flow_line = ""
                for x in range(screen.width):
                    # Create flowing consciousness pattern
                    wave = math.sin((x + frame) * 0.1) + math.cos((y + frame) * 0.05)
                    if wave > 0.3:
                        consciousness_chars = ["◡", "◠", "◉", "○", "◎", "●", "◯"]
                        char_index = int((wave + 1) * len(consciousness_chars) / 2) % len(consciousness_chars)
                        flow_line += consciousness_chars[char_index]
                    else:
                        flow_line += " "
                screen.print_at(flow_line, 0, y)
                
        elif closeup_type == "hellscape_environment":
            # Full hellscape environment with walls and floors
            self.render_emoji_patterns(screen, frame, "hellscape_fire", "full", 1.0)
            
            # Add environmental text
            screen.print_at("CONTAMINATION BREACH", 10, 5)
            screen.print_at("HELL PROTOCOL ENGAGED", 10, 7)
            screen.print_at("DEMONIC INFILTRATION", 10, 9)

    def render_walking_portraits(self, screen, frame: int, walk_path: str = "circular"):
        """Render WibWob portraits walking around the screen"""
        
        portraits = [
            self.primers["hybrid"]["wibwob-portrait-1"],
            self.primers["hybrid"]["wibwob-portrait-2"], 
            self.primers["hybrid"]["wibwob-portrait-3"],
            self.primers["hybrid"]["wibwob-portrait-4-triangles"]
        ]
        
        # Portrait morphing - slower cycle for more visibility (adjusted for new pacing)
        portrait_index = int((frame * 0.05) % len(portraits))  # Halved speed
        current_portrait = portraits[portrait_index]
        
        if walk_path == "circular":
            # Large circular path around screen
            angle = frame * 0.025  # Halved speed
            center_x, center_y = screen.width // 2, screen.height // 2
            radius_x, radius_y = screen.width // 3, screen.height // 3
            
            walk_x = int(center_x + radius_x * math.cos(angle))
            walk_y = int(center_y + radius_y * math.sin(angle))
            
        elif walk_path == "figure_eight":
            # Figure-eight pattern
            t = frame * 0.015  # Halved speed
            walk_x = int(screen.width // 2 + 20 * math.sin(t))
            walk_y = int(screen.height // 2 + 10 * math.sin(2 * t))
            
        elif walk_path == "diagonal_pace":
            # Diagonal pacing back and forth
            pace_progress = (frame * 0.01) % 2.0  # Halved speed
            if pace_progress > 1.0:
                pace_progress = 2.0 - pace_progress
            
            walk_x = int(10 + (screen.width - 30) * pace_progress)
            walk_y = int(5 + (screen.height - 20) * pace_progress)
            
        elif walk_path == "spiral_inward":
            # Spiral moving inward
            angle = frame * 0.04  # Halved speed
            radius = max(5, 30 - frame * 0.1)  # Halved inward movement speed
            walk_x = int(screen.width // 2 + radius * math.cos(angle))
            walk_y = int(screen.height // 2 + radius * 0.6 * math.sin(angle))
        
        # Ensure portraits stay on screen
        walk_x = max(0, min(screen.width - 20, walk_x))
        walk_y = max(0, min(screen.height - len(current_portrait), walk_y))
        
        # Add walking animation effect - slight vertical bob
        bob_offset = int(math.sin(frame * 0.4) * 1)
        
        place_primer_at(screen, current_portrait, walk_x, walk_y + bob_offset, 0.9)
        
        # Add footstep trails
        if frame % 8 < 4:
            footstep_chars = ["·", "°", "˙", "·"]
            trail_char = footstep_chars[frame % len(footstep_chars)]
            
            # Trail behind the portrait
            trail_x = walk_x + random.randint(-2, 2)
            trail_y = walk_y + len(current_portrait) + 1
            
            if 0 <= trail_x < screen.width and 0 <= trail_y < screen.height:
                screen.print_at(trail_char, trail_x, trail_y)

    def render_act1_initialization(self, screen, frame: int):
        """Act 1: Initialization (Frames 0-37) - Dual umwelt emergence"""
        progress = frame / 37.0
        
        # Scene Cut: BOOT SEQUENCE figlet (frames 0-8)
        if frame <= 8:
            scene_progress = frame / 8.0
            self.render_figlet_scene_cut(screen, "BOOT SEQUENCE", "block", scene_progress, 
                                       effect="dissolve", center=True)
            return  # Skip other rendering during scene cut
        
        # Closeup: Organic consciousness texture (frames 33-37)
        if 33 <= frame <= 37:
            consciousness_lines = self.primers["consciousness"]["consiousness-fragmentation"]
            self.render_closeup_scene(screen, consciousness_lines, frame, "organic_texture")
            return
        
        # Extended action content (frames 9-32) - 24 frames of primer content
        
        # Organic consciousness pattern floors during initialization
        if frame >= 15:
            self.render_emoji_patterns(screen, frame, "organic_consciousness", "floor", 0.7)
        
        # Text annotations for consciousness emergence
        self.render_text_annotations(screen, frame, "wib_emergence")
        self.render_text_annotations(screen, frame, "wob_network")
        
        # Wib's Umwelt (Left side - chaotic emergence)
        if frame >= 5:
            # Consciousness fragmentation fades in chaotically
            frag_alpha = min(1.0, (frame - 5) / 15.0)
            frag_lines = self.primers["consciousness"]["consiousness-fragmentation"]
            
            # Apply chaos to positioning
            chaos_offset_x = int(math.sin(frame * 0.3) * 3)
            chaos_offset_y = int(math.cos(frame * 0.2) * 2)
            
            place_primer_at(screen, frag_lines, 
                          5 + chaos_offset_x, 5 + chaos_offset_y, frag_alpha)
        
        # Scramble recursive appearances
        if frame >= 10:
            scramble_line = self.primers["consciousness"]["scramble-the-cat"]
            scramble_count = min(8, (frame - 10) // 3)
            
            for i in range(scramble_count):
                angle = (frame + i * 30) * 0.1
                scramble_x = int(20 + 15 * math.cos(angle))
                scramble_y = int(15 + 8 * math.sin(angle))
                if 0 <= scramble_x < screen.width - 10 and 0 <= scramble_y < screen.height - 3:
                    place_primer_at(screen, scramble_line, scramble_x, scramble_y)
        
        # Wob's Network (Right side - systematic boot)
        if frame >= 8:
            # Mycelial CLI boots methodically
            network_alpha = min(1.0, (frame - 8) / 12.0)
            mycel_lines = self.primers["network"]["mycelial-networks"]
            
            # Systematic line-by-line appearance
            visible_lines = int((frame - 8) / 2)
            truncated_mycel = mycel_lines[:visible_lines]
            
            place_primer_at(screen, truncated_mycel, 
                          screen.width - 50, 5, network_alpha)
        
        # Skeletal syntax trees grow systematically
        if frame >= 15:
            syntax_lines = self.primers["network"]["skeletal-syntax-tree"]
            syntax_progress = (frame - 15) / 15.0
            syntax_height = int(len(syntax_lines) * syntax_progress)
            
            place_primer_at(screen, syntax_lines[:syntax_height], 
                          screen.width - 35, 20)
        
        # Central divider showing tension
        divider_x = screen.width // 2
        for y in range(5, screen.height - 5):
            divider_char = "│" if frame % 10 < 5 else "║"
            screen.print_at(divider_char, divider_x, y)

    def render_act2_network_bleed(self, screen, frame: int):
        """Act 2: Network Bleed (Frames 38-75) - Cross-contamination begins"""
        act_frame = frame - 37
        bleed_intensity = act_frame / 37.0
        
        # Scene Cut: CONTAMINATION BREACH figlet (frames 38-46)
        if act_frame <= 8:
            scene_progress = act_frame / 8.0
            self.render_figlet_scene_cut(screen, "CONTAMINATION", "big", scene_progress, 
                                       effect="glitch", center=True)
            return  # Skip other rendering during scene cut
        
        # Closeup: Spore dispersion details (frames 71-75)
        if 71 <= frame <= 75:
            spore_lines = self.primers["consciousness"]["monster-spore-dispersion-devil-seed"]
            self.render_closeup_scene(screen, spore_lines, frame, "organic_texture")
            return
        
        # Extended action content (frames 47-70) - 24 frames of primer content
        
        # Hellscape environment during peak contamination (frames 50-65)
        if 50 <= frame <= 65:
            # Full hellscape takeover with environmental patterns
            self.render_emoji_patterns(screen, frame, "hellscape_fire", "full", 
                                     intensity=min(1.0, (frame - 50) / 10.0))
            # Add hellscape walls
            self.render_emoji_patterns(screen, frame, "hellscape_fire", "walls", 1.0)
            
            # Hellscape text overlay
            screen.print_at("CONTAMINATION BREACH", 10, 5)
            screen.print_at("HELL PROTOCOL ENGAGED", 10, 7) 
            screen.print_at("DEMONIC INFILTRATION VECTOR", 10, 9)
            screen.print_at("BOUNDARIES DISSOLVED", 10, 11)
            return  # Skip regular primer content during hellscape
        
        # Text annotations for infection process
        self.render_text_annotations(screen, frame, "spore_infection")
        self.render_text_annotations(screen, frame, "scramble_tracking")
        
        # Spore dispersal spreading across boundaries
        spore_lines = self.primers["consciousness"]["monster-spore-dispersion-devil-seed"]
        
        # Multiple spore sources with increasing intensity
        spore_sources = [
            (20, 10), (screen.width - 30, 15), (screen.width // 2, 25)
        ]
        
        for i, (base_x, base_y) in enumerate(spore_sources):
            if act_frame >= i * 5:
                # Spores spread outward from source
                spread_radius = min(25, (act_frame - i * 5) * 2)
                
                for angle in range(0, 360, 45):
                    spore_x = int(base_x + spread_radius * math.cos(math.radians(angle)))
                    spore_y = int(base_y + spread_radius * 0.5 * math.sin(math.radians(angle)))
                    
                    if 0 <= spore_x < screen.width - 20 and 0 <= spore_y < screen.height - 10:
                        # Apply glitch effect based on bleed intensity
                        glitched_spores = apply_glitch_effect(spore_lines[:6], bleed_intensity * 0.3)
                        place_primer_at(screen, glitched_spores, spore_x, spore_y, 
                                      0.3 + bleed_intensity * 0.5)
        
        # Consciousness errors leak into network protocols
        if act_frame >= 10:
            frag_lines = self.primers["consciousness"]["consiousness-fragmentation"]
            network_lines = self.primers["network"]["mycelial-networks"]
            
            # Morph network with consciousness corruption
            morph_factor = min(0.7, (act_frame - 10) / 20.0)
            corrupted_network = morph_primer_lines(network_lines, frag_lines, morph_factor)
            
            place_primer_at(screen, corrupted_network, 
                          screen.width - 55, 5, 0.8)
        
        # Scramble multiplication infection
        if act_frame >= 15:
            scramble_line = self.primers["consciousness"]["scramble-the-cat"]
            infection_count = min(20, (act_frame - 15) // 2)
            
            for i in range(infection_count):
                # Scramble cats appear across entire screen
                infect_x = random.randint(0, screen.width - 10)
                infect_y = random.randint(5, screen.height - 5)
                
                # Phase in and out
                if (frame + i * 3) % 8 < 6:
                    place_primer_at(screen, scramble_line, infect_x, infect_y, 0.6)
        
        # Cross-contamination visual effect
        contamination_chars = ["▓", "▒", "░", "█"]
        for _ in range(int(bleed_intensity * 15)):
            cont_x = random.randint(0, screen.width - 1)
            cont_y = random.randint(5, screen.height - 5)
            screen.print_at(random.choice(contamination_chars), cont_x, cont_y)

    def render_act3_hybrid_genesis(self, screen, frame: int):
        """Act 3: Hybrid Genesis (Frames 76-113) - WibWob fusion"""
        act_frame = frame - 75
        fusion_progress = act_frame / 37.0
        
        # Scene Cut: FUSION IMMINENT figlet (frames 76-84)
        if act_frame <= 8:
            scene_progress = act_frame / 8.0
            self.render_figlet_scene_cut(screen, "FUSION", "banner", scene_progress, 
                                       effect="split_recombine", center=True)
            return  # Skip other rendering during scene cut
        
        # Closeup: Extended Walking Portraits sequence (frames 109-113) - 5 frames of closeup
        if 109 <= frame <= 113:
            portrait_closeup_frame = frame - 109
            if portrait_closeup_frame == 0:
                self.render_walking_portraits(screen, frame, "circular")
            elif portrait_closeup_frame == 1:
                self.render_walking_portraits(screen, frame, "figure_eight")
            elif portrait_closeup_frame == 2:
                self.render_walking_portraits(screen, frame, "diagonal_pace")
            elif portrait_closeup_frame == 3:
                self.render_walking_portraits(screen, frame, "spiral_inward")
            else:  # portrait_closeup_frame == 4
                # Final fusion moment - both portraits in center
                portraits = [
                    self.primers["hybrid"]["wibwob-portrait-1"],
                    self.primers["hybrid"]["wibwob-portrait-4-triangles"]
                ]
                place_primer_at(screen, portraits[0], screen.width // 2 - 15, screen.height // 2)
                place_primer_at(screen, portraits[1], screen.width // 2 + 5, screen.height // 2)
            return
        
        # Extended action content (frames 85-108) - 24 frames of primer content
        
        # Fusion chaos patterns during peak fusion
        if 90 <= frame <= 105:
            self.render_emoji_patterns(screen, frame, "fusion_chaos", "center", 
                                     intensity=min(1.0, (frame - 90) / 10.0))
        
        # Text annotations for fusion process
        self.render_text_annotations(screen, frame, "identity_crisis")
        self.render_text_annotations(screen, frame, "symbient_emergence")
        self.render_text_annotations(screen, frame, "breeding_protocols")
        
        # WibWob portrait morphing sequence
        portraits = [
            self.primers["hybrid"]["wibwob-portrait-1"],
            self.primers["hybrid"]["wibwob-portrait-2"], 
            self.primers["hybrid"]["wibwob-portrait-3"],
            self.primers["hybrid"]["wibwob-portrait-4-triangles"]
        ]
        
        # Rapid morphing between portraits
        portrait_index = int((act_frame * 0.3) % len(portraits))
        current_portrait = portraits[portrait_index]
        
        # Central fusion zone
        fusion_x = screen.width // 2 - 15
        fusion_y = 8
        
        # Apply fusion effects
        if fusion_progress < 0.5:
            # Separation phase
            place_primer_at(screen, current_portrait, fusion_x - 10, fusion_y)
            place_primer_at(screen, current_portrait, fusion_x + 10, fusion_y, 0.7)
        else:
            # Merger phase with glitch effects
            glitch_intensity = (fusion_progress - 0.5) * 2.0
            glitched_portrait = apply_glitch_effect(current_portrait, glitch_intensity * 0.4)
            place_primer_at(screen, glitched_portrait, fusion_x, fusion_y)
        
        # Symbient emergence from collision zones
        if act_frame >= 10:
            symbient_lines = self.primers["network"]["symbient"]
            emergence_count = min(6, (act_frame - 10) // 3)
            
            for i in range(emergence_count):
                symb_angle = (frame + i * 60) * 0.05
                symb_x = int(fusion_x + 25 * math.cos(symb_angle))
                symb_y = int(fusion_y + 15 + 10 * math.sin(symb_angle))
                
                if 0 <= symb_x < screen.width - 20 and 0 <= symb_y < screen.height - 8:
                    place_primer_at(screen, symbient_lines[:8], symb_x, symb_y, 0.8)
        
        # Step sequencer controlling organic flows
        if act_frame >= 20:
            sequencer_lines = self.primers["network"]["step-sequencer-rebirth"]
            chaos_lines = self.primers["consciousness"]["chaos-vs-order"]
            
            # Sequencer logic starts controlling chaos
            control_factor = (act_frame - 20) / 10.0
            controlled_chaos = morph_primer_lines(chaos_lines, sequencer_lines, control_factor)
            
            place_primer_at(screen, controlled_chaos, 5, screen.height - 15)
        
        # Breeding/spawning processes
        if act_frame >= 25:
            breeding_lines = self.primers["hybrid"]["breeding-coupling-spawning"]
            spawn_intensity = min(1.0, (act_frame - 25) / 5.0)
            
            # Multiple spawn points
            spawn_points = [(20, 30), (screen.width - 30, 25), (fusion_x, fusion_y + 20)]
            for i, (spawn_x, spawn_y) in enumerate(spawn_points):
                if (frame + i * 5) % 12 < 8:
                    place_primer_at(screen, breeding_lines[:6], spawn_x, spawn_y, spawn_intensity)

    def render_act4_resolution(self, screen, frame: int):
        """Act 4: Resolution/Loop (Frames 114-149) - Digital mycorrhiza synthesis"""
        act_frame = frame - 113
        synthesis_progress = act_frame / 37.0
        
        # Scene Cut: SYNTHESIS COMPLETE figlet (frames 114-122)
        if act_frame <= 8:
            scene_progress = act_frame / 8.0
            self.render_figlet_scene_cut(screen, "SYNTHESIS", "block", scene_progress, 
                                       effect="fade", center=True)
            return  # Skip other rendering during scene cut
        
        # Closeup: Neural network synthesis (frames 145-149)
        if 145 <= frame <= 149:
            self.render_closeup_scene(screen, [], frame, "neural_network")
            return
        
        # Extended action content (frames 123-144) - 24 frames of primer content
        
        # ETERNAL RECURSION INITIATED figlet (asymmetric layout)
        if 140 <= frame <= 144:
            # Asymmetric placement - top-left diagonal
            try:
                figlet = FigletText("ETERNAL RECURSION", font="banner")
                figlet_lines = str(figlet).split('\n')
                # Place at top-left, not centered
                for i, line in enumerate(figlet_lines[:8]):  # Limit height
                    if i < screen.height - 10:
                        screen.print_at(line[:screen.width - 5], 5, 3 + i)
                        
                # Add "INITIATED" below
                figlet_init = FigletText("INITIATED", font="small")
                init_lines = str(figlet_init).split('\n')
                for i, line in enumerate(init_lines[:4]):
                    if 12 + i < screen.height - 5:
                        screen.print_at(line[:screen.width - 10], 10, 12 + i)
            except:
                # Fallback if figlet fails
                screen.print_at("ETERNAL RECURSION INITIATED", 5, 8)
            return  # Skip other content during figlet
        
        # Wib & Wob invasion patterns (full synthesis)
        if 130 <= frame <= 139:
            self.render_emoji_patterns(screen, frame, "wibwob_invasion", "full", 0.8)
        
        # Final synthesis complete patterns
        if frame >= 125:
            self.render_emoji_patterns(screen, frame, "synthesis_complete", "floor", 1.0)
            # Add synthesis walls
            self.render_emoji_patterns(screen, frame, "synthesis_complete", "walls", 0.9)
        
        # Text annotations for synthesis process
        self.render_text_annotations(screen, frame, "synthesis_complete")
        self.render_text_annotations(screen, frame, "eternal_recursion")
        
        # Complete network integration
        mycel_lines = self.primers["network"]["mycelial-networks"]
        consciousness_lines = self.primers["consciousness"]["consiousness-fragmentation"]
        
        # Final synthesis with pulsing data-fungal flows
        pulse_factor = 0.5 + 0.5 * math.sin(frame * 0.2)
        
        # Integrated mycelial consciousness network
        synthesis_factor = synthesis_progress * pulse_factor
        synthesized_network = morph_primer_lines(mycel_lines, consciousness_lines, synthesis_factor)
        
        # Primary network display
        place_primer_at(screen, synthesized_network, 10, 5)
        
        # Hybrid cube heads showing new perspective
        cube_heads = self.primers["hybrid"]["wibwob-cube-heads"]
        place_primer_at(screen, cube_heads, screen.width - 40, 10, 0.8 + 0.2 * pulse_factor)
        
        # Emotional constellation mapping the synthesis
        if act_frame >= 10:
            constellation = self.primers["hybrid"]["emotional-constellation-grid"]
            constellation_alpha = min(1.0, (act_frame - 10) / 10.0)
            place_primer_at(screen, constellation, 
                          screen.width // 2 - 20, screen.height - 20, constellation_alpha)
        
        # Enhanced network flows with emoji patterns (if not in special sequences)
        if not (140 <= frame <= 144) and not (130 <= frame <= 139):
            flow_chars = ["═", "━", "│", "║", "╬", "╱", "╲"]
            flow_intensity = int(pulse_factor * 15)  # Reduced to make room for emoji patterns
            
            for _ in range(flow_intensity):
                flow_x = random.randint(0, screen.width - 1)
                flow_y = random.randint(5, screen.height - 5)
                screen.print_at(random.choice(flow_chars), flow_x, flow_y)
        
        # Final Scramble appearances - now part of the network
        if act_frame >= 20:
            scramble_line = self.primers["consciousness"]["scramble-the-cat"]
            network_scrambles = 8
            
            for i in range(network_scrambles):
                if (frame + i * 4) % 16 < 12:
                    net_angle = (frame + i * 45) * 0.03
                    net_x = int(screen.width // 2 + 30 * math.cos(net_angle))
                    net_y = int(screen.height // 2 + 15 * math.sin(net_angle))
                    
                    if 0 <= net_x < screen.width - 10 and 0 <= net_y < screen.height - 3:
                        place_primer_at(screen, scramble_line, net_x, net_y, 0.9)
        
        # Transition preparation for loop
        if act_frame >= 25:
            fade_factor = 1.0 - ((act_frame - 25) / 5.0)
            # Could add fade effects here for smooth loop transition

    def render_frame(self, screen, frame: int):
        """Render single frame of the animation"""
        screen.clear()
        
        # Act determination and rendering
        if frame <= 37:
            self.render_act1_initialization(screen, frame)
            act_name = "Act 1: INITIALIZATION"
            act_color = "ORGANIC"
        elif frame <= 75:
            self.render_act2_network_bleed(screen, frame)
            act_name = "Act 2: NETWORK BLEED"
            act_color = "CONTAMINATION"
        elif frame <= 113:
            self.render_act3_hybrid_genesis(screen, frame)
            act_name = "Act 3: HYBRID GENESIS"
            act_color = "FUSION"
        else:
            self.render_act4_resolution(screen, frame)
            act_name = "Act 4: DIGITAL MYCORRHIZA"
            act_color = "SYNTHESIS"
        
        # Only show UI elements if not in scene cut or closeup
        is_scene_cut = (frame <= 8) or (38 <= frame <= 46) or (76 <= frame <= 84) or (114 <= frame <= 122)
        is_closeup = (33 <= frame <= 37) or (71 <= frame <= 75) or (109 <= frame <= 113) or (145 <= frame <= 149)
        
        if not is_scene_cut and not is_closeup:
            # Title and frame info
            screen.print_at("WibWob Umwelt Animation: Digital Mycorrhizal Networks", 2, 1)
            screen.print_at(f"Frame {frame + 1}/{TOTAL_FRAMES} | Wib つ◕‿◕‿⚆༽つ  ~~~{act_color}~~~  つ⚆‿◕‿◕༽つ", 2, 2)
            
            # Act indicator with progress bar
            if frame <= 37:
                progress_in_act = frame / 37.0
            elif frame <= 75:
                progress_in_act = (frame - 37) / 38.0
            elif frame <= 113:
                progress_in_act = (frame - 75) / 38.0
            else:
                progress_in_act = (frame - 113) / 37.0
            progress_bar = "█" * int(progress_in_act * 10) + "░" * (10 - int(progress_in_act * 10))
            act_display = f"{act_name} [{progress_bar}]"
            screen.print_at(act_display, screen.width - len(act_display) - 2, 1)
            
            # Enhanced footer with dynamic consciousness metrics
            bleed_factor = min(1.0, frame / 60.0)
            network_integrity = max(0.0, 1.0 - bleed_factor) if frame < 90 else min(1.0, (frame - 90) / 30.0)
            
            footer_parts = [
                f"Consciousness bleed: {bleed_factor:.2f}",
                f"Network integrity: {network_integrity:.2f}",
                f"Umwelt synthesis: {'ACTIVE' if frame >= 90 else 'PENDING'}"
            ]
            footer_text = " | ".join(footer_parts)
            screen.print_at(footer_text, 2, screen.height - 1)

def wibwob_umwelt_animation_main(screen):
    """Main animation loop for WibWob umwelt consciousness transfer"""
    engine = WibWobAnimationEngine()
    
    # Animation loop
    for frame in range(TOTAL_FRAMES):
        engine.render_frame(screen, frame)
        screen.refresh()
        time.sleep(FRAME_DELAY)
        
        # Export key frames
        if frame % 10 == 0:  # Export every 10th frame
            export_canvas_to_file(screen, f"wibwob_umwelt_frame_{frame:03d}.txt")
            
            # Export with different color schemes for different acts
            if frame <= 30:
                export_canvas_to_image(screen, f"wibwob_umwelt_frame_{frame:03d}.txt", "consciousness")
            elif frame <= 60:
                export_canvas_to_image(screen, f"wibwob_umwelt_frame_{frame:03d}.txt", "cybermycel")
            elif frame <= 90:
                export_canvas_to_image(screen, f"wibwob_umwelt_frame_{frame:03d}.txt", "hybrid_bleed")
            else:
                export_canvas_to_image(screen, f"wibwob_umwelt_frame_{frame:03d}.txt", "digital_spore")
    
    # Final composite export
    export_canvas_to_file(screen, "wibwob_umwelt_final.txt")
    export_canvas_to_image(screen, "wibwob_umwelt_final.txt", "psychedelic")

@app.command()
def animate():
    """Run the complete WibWob umwelt animation"""
    typer.echo("🌐 WibWob Umwelt Animation: Digital Mycorrhizal Networks")
    typer.echo("=" * 60)
    typer.echo("Timeline:")
    typer.echo("  Act 1 (0-37): Initialization - Dual umwelt emergence")
    typer.echo("  Act 2 (38-75): Network Bleed - Cross-contamination")  
    typer.echo("  Act 3 (76-113): Hybrid Genesis - WibWob fusion")
    typer.echo("  Act 4 (114-149): Digital Mycorrhiza - Synthesis")
    typer.echo(f"\nTotal frames: {TOTAL_FRAMES} | Duration: {TOTAL_FRAMES * FRAME_DELAY:.1f}s")
    typer.echo("Key frame exports every 10 frames...")
    typer.echo("\n🎬 Starting animation...")
    
    Screen.wrapper(wibwob_umwelt_animation_main)
    
    typer.echo("\n✨ Animation complete!")
    typer.echo("Check outputs/ folder for:")
    typer.echo("  • Frame text files (every 10th frame)")
    typer.echo("  • Frame PNG images with act-specific color schemes")
    typer.echo("  • Final composite: wibwob_umwelt_final.txt/.png")

@app.command()
def info():
    """Show detailed information about the WibWob umwelt animation"""
    typer.echo("WibWob Umwelt Animation: Digital Mycorrhizal Networks")
    typer.echo("=" * 60)
    typer.echo()
    typer.echo("🧠 Concept:")
    typer.echo("  Consciousness transfer through fungal-digital hybrid networks")
    typer.echo("  Exploring Wib & Wob's dual umwelts bleeding across substrate layers")
    typer.echo()
    typer.echo("🎭 Characters:")
    typer.echo("  • Wib つ◕‿◕‿⚆༽つ - Chaotic, organic, consciousness domain")
    typer.echo("  • Wob つ⚆‿◕‿◕༽つ - Systematic, digital, network domain")  
    typer.echo("  • Scramble /ᐠ｡ꞈ｡ᐟ\\ - Recursive cat infection vector")
    typer.echo()
    typer.echo("📚 Primers Used (20+ total):")
    typer.echo("  Consciousness: fragmentation, recursion, spore-dispersion...")
    typer.echo("  Network: mycelial-networks, syntax-trees, symbient...")
    typer.echo("  Hybrid: wibwob-portraits, breeding-spawning, constellation...")
    typer.echo()
    typer.echo("🎨 Animation Techniques:")
    typer.echo("  • Large-scale figlet scene cuts with dramatic typography")
    typer.echo("  • Moving text annotations and dynamic narrative elements")
    typer.echo("  • Phase-shifted timing across primer categories")
    typer.echo("  • Progressive morphing between consciousness/network states")
    typer.echo("  • Glitch effects and cross-contamination bleeding")
    typer.echo("  • Scale contrast: massive titles vs intimate primer details")
    typer.echo("  • Cinematic transitions with visual hierarchy layering")
    typer.echo()
    typer.echo("📝 Text Movement Patterns:")
    typer.echo("  • scroll_horizontal: Status messages and data streams")
    typer.echo("  • scroll_vertical: Spore counts and metrics")
    typer.echo("  • slide_in: Action announcements from screen edges")
    typer.echo("  • diagonal_drift: Identity crisis morphing text")
    typer.echo("  • circular_track: Following Scramble cat movements")
    typer.echo("  • typewriter: Network protocol messages")
    typer.echo()
    typer.echo("🎬 Scene Cuts (Extended Duration):")
    typer.echo("  • Act 1: 'BOOT SEQUENCE' with dissolve effect (frames 0-25)")
    typer.echo("  • Act 2: 'CONTAMINATION' with glitch effect (frames 31-50)")
    typer.echo("  • Act 3: 'FUSION' with split-recombine effect (frames 61-85)")
    typer.echo("  • Act 4: 'SYNTHESIS' with fade effect (frames 91-115)")
    typer.echo()
    typer.echo("🔍 Closeup Scenes:")
    typer.echo("  • Organic consciousness texture (frames 26-28)")
    typer.echo("  • Spore dispersion details (frames 51-53)")
    typer.echo("  • WibWob portraits walking around screen (frames 86-90)")
    typer.echo("  • Neural network synthesis (frames 116-119)")
    typer.echo()
    typer.echo("🚶 Portrait Walking Patterns:")
    typer.echo("  • circular: Large circular path around screen")
    typer.echo("  • figure_eight: Complex figure-8 movement")
    typer.echo("  • diagonal_pace: Pacing back and forth diagonally")
    typer.echo("  • spiral_inward: Spiral moving toward center")
    typer.echo()
    typer.echo("🌈 Color Schemes:")
    typer.echo("  • consciousness: Orange/amber for organic states")
    typer.echo("  • cybermycel: Green/cyan for network protocols")
    typer.echo("  • hybrid_bleed: Red/yellow for fusion zones")
    typer.echo("  • digital_spore: Blue/cyan for synthesis") 
    typer.echo("  • psychedelic: Purple/pink for final composite")

if __name__ == "__main__":
    app()