#!/usr/bin/env python3
"""
Dada Collage: Anti-Rational Chaos and Chance Operations

Historical Context:
Dada emerged around 1916 during World War I as an anti-war, anti-art movement.
Artists like Tristan Tzara, Hugo Ball, and Marcel Duchamp rejected rational 
thought and traditional artistic values. They embraced chance, randomness, 
and absurdity as creative methods, often using cut-up techniques and 
random placement to create collages.

Design Principles:
- Rejection of logic, reason, and aestheticism
- Embrace of chance and randomness as creative forces
- Anti-rational, anti-establishment stance
- Spontaneous and anarchic composition
- Found objects and text fragments
- Chaos as organizing principle

ASCII Art Techniques Used:
- Random scatter placement with reproducible seed
- Multiple overlapping text elements
- Chaotic positioning that defies traditional layout
- Anti-grid approach with intentional disorder
- Chance-based composition algorithms

LLM Learning Objectives:
- Understand how randomness can be controlled and reproduced
- Learn anti-design principles and chaotic layout methods
- Practice random positioning algorithms with constraints
- Explore the concept of controlled chaos in generative art
"""

# ============================================================================
# IMPORTS
# ============================================================================

import math
import random
import sys
import os
from typing import List, Tuple

# Add shared utilities to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', 'shared'))
from common_functions import (
    load_primer, place_primer_at, place_figlet_at,
    setup_screen_with_title, add_movement_description, finalize_and_export,
    calculate_spiral_positions, calculate_grid_positions, calculate_random_positions,
    draw_box_border, draw_rough_border
)

from asciimatics.screen import Screen
from asciimatics.renderers import FigletText
from time import sleep

# ============================================================================
# CONFIGURATION
# ============================================================================

# Movement metadata
MOVEMENT_NAME = "dada_collage"
MOVEMENT_TITLE = "Dada Collage Movement"
MOVEMENT_PERIOD = "1920s"
MOVEMENT_DESCRIPTION = "Dada: Anti-rational, chance operations, rejection of logic and reason"

# Visual configuration
COLOR_SCHEME = "terminal"
SLEEP_DURATION = 3

# Primers used in this movement
PRIMERS_USED = [
    "chaos-vs-order",
    "scramble-the-cat"
]

# Chaos configuration
RANDOM_SEED = 42  # For reproducible chaos
CHAOS_SCATTER_COUNT = 8
SCRAMBLE_COUNT = 5

# Animation configuration
ANIMATION_FRAMES = 60  # Total frames for animation
ANIMATION_FPS = 6.7    # Chaotic pacing (0.15s per frame)
CHAOS_BURST_PROBABILITY = 0.3  # 30% chance per frame

# ============================================================================
# MOVEMENT-SPECIFIC UTILITIES
# ============================================================================

def create_dada_chaos_scatter(screen, primer_lines: List[str], scatter_count: int) -> None:
    """
    Create random scatter placement in pure Dada style
    Uses chance operations to place text fragments randomly across screen
    
    Args:
        screen: Asciimatics Screen object
        primer_lines: Text to scatter randomly
        scatter_count: Number of random placements
    """
    for _ in range(scatter_count):
        # Random position anywhere on screen
        rand_x = random.randint(5, screen.width - 30)
        rand_y = random.randint(5, screen.height - 15)
        
        # Use only portion of primer (fragment approach)
        fragment_length = min(10, len(primer_lines))
        primer_fragment = primer_lines[:fragment_length]
        
        place_primer_at(screen, primer_fragment, rand_x, rand_y)

def add_anti_rational_text(screen) -> None:
    """
    Add anti-rational text elements scattered randomly
    Represents Dada rejection of traditional meaning and order
    """
    anti_words = ["ANTI", "ART", "RATIONAL", "CHAOS", "VOID", "NOISE"]
    
    for word in anti_words:
        # Random placement for each word
        word_x = random.randint(10, screen.width - len(word) - 10)
        word_y = random.randint(8, screen.height - 8)
        screen.print_at(word, word_x, word_y)

def create_chance_operations(screen, primer_lines: List[str]) -> None:
    """
    Implement chance operations - random placement without traditional logic
    Multiple instances of same primer at random angles/positions
    """
    for _ in range(SCRAMBLE_COUNT):
        rand_x = random.randint(10, screen.width - 20)
        rand_y = random.randint(8, screen.height - 12)
        
        # Place primer with random alpha for overlapping effect
        alpha_factor = random.choice([0.6, 0.8, 1.0])
        if alpha_factor < 1.0:
            # Simulate transparency by random character placement
            modified_lines = []
            for line in primer_lines:
                modified_line = ""
                for char in line:
                    if char != ' ' and random.random() < alpha_factor:
                        modified_line += char
                    else:
                        modified_line += ' '
                modified_lines.append(modified_line)
            place_primer_at(screen, modified_lines, rand_x, rand_y)
        else:
            place_primer_at(screen, primer_lines, rand_x, rand_y)

# ============================================================================
# ANIMATION-SPECIFIC FUNCTIONS
# ============================================================================

def animate_chaos_scatter(screen, chaos_lines: List[str], frame: int) -> None:
    """
    Animate random scatter with frame-based variation
    Elements appear/disappear and change positions each frame
    """
    # Vary scatter count based on frame for chaos
    frame_scatter_count = CHAOS_SCATTER_COUNT + random.randint(-3, 3)
    frame_scatter_count = max(1, frame_scatter_count)  # Ensure minimum
    
    for i in range(frame_scatter_count):
        # Each element has chance to appear based on frame
        if random.random() < 0.7:  # 70% chance to appear
            rand_x = random.randint(5, screen.width - 30)
            rand_y = random.randint(5, screen.height - 15)
            
            # Fragment size varies per frame
            fragment_length = random.randint(3, min(15, len(chaos_lines)))
            primer_fragment = chaos_lines[:fragment_length]
            
            # Random transparency effect
            alpha = random.choice([0.4, 0.6, 0.8, 1.0])
            if alpha < 1.0:
                # Apply transparency through character removal
                transparent_fragment = []
                for line in primer_fragment:
                    trans_line = ""
                    for char in line:
                        if char != ' ' and random.random() < alpha:
                            trans_line += char
                        else:
                            trans_line += ' '
                    transparent_fragment.append(trans_line)
                place_primer_at(screen, transparent_fragment, rand_x, rand_y)
            else:
                place_primer_at(screen, primer_fragment, rand_x, rand_y)

def animate_chance_operations(screen, scramble_lines: List[str], frame: int) -> None:
    """
    Animate chance operations with scramble cats appearing/disappearing
    """
    # Variable number of cats per frame
    frame_scramble_count = SCRAMBLE_COUNT + random.randint(-2, 4)
    frame_scramble_count = max(0, frame_scramble_count)
    
    for i in range(frame_scramble_count):
        # Staggered appearance - some cats appear later in sequence
        if frame >= i * 3:  # Delay based on index
            # Random blink effect - cats appear/disappear
            if random.random() < 0.8:  # 80% chance to appear
                rand_x = random.randint(10, screen.width - 20)
                rand_y = random.randint(8, screen.height - 12)
                
                # Random rotation effect by selecting different parts
                start_line = random.randint(0, max(0, len(scramble_lines) - 8))
                cat_fragment = scramble_lines[start_line:start_line + 8]
                
                # Random alpha for overlapping chaos
                alpha_factor = random.choice([0.3, 0.5, 0.7, 0.9, 1.0])
                if alpha_factor < 1.0:
                    modified_lines = []
                    for line in cat_fragment:
                        modified_line = ""
                        for char in line:
                            if char != ' ' and random.random() < alpha_factor:
                                modified_line += char
                            else:
                                modified_line += ' '
                        modified_lines.append(modified_line)
                    place_primer_at(screen, modified_lines, rand_x, rand_y)
                else:
                    place_primer_at(screen, cat_fragment, rand_x, rand_y)

def animate_anti_rational_text(screen, frame: int) -> None:
    """
    Animate anti-rational text with random appearance/corruption
    """
    anti_words = ["ANTI", "ART", "RATIONAL", "CHAOS", "VOID", "NOISE", "DESTROY", "CREATE"]
    
    # Add some nonsense words for extra chaos
    if random.random() < 0.3:
        nonsense = ["ZZZZ", "####", "!!!!", "????", "XXXX", "BLAH"]
        anti_words.extend(nonsense)
    
    # Random number of words per frame
    word_count = random.randint(3, len(anti_words))
    selected_words = random.sample(anti_words, word_count)
    
    for word in selected_words:
        # Random chance for each word to appear
        if random.random() < 0.6:  # 60% chance
            word_x = random.randint(10, screen.width - len(word) - 10)
            word_y = random.randint(8, screen.height - 8)
            
            # Occasional text corruption
            if random.random() < 0.2:  # 20% chance of corruption
                corrupted_word = ""
                for char in word:
                    if random.random() < 0.7:
                        corrupted_word += char
                    else:
                        corrupted_word += random.choice(['*', '#', '@', '%', '&'])
                screen.print_at(corrupted_word, word_x, word_y)
            else:
                screen.print_at(word, word_x, word_y)

def chaos_burst(screen, frame: int) -> None:
    """
    Create random chaos burst - screen-wide noise effect
    """
    noise_chars = ['*', '#', '@', '%', '&', '!', '?', '~', '^', '|']
    burst_intensity = random.randint(15, 40)
    
    for _ in range(burst_intensity):
        noise_x = random.randint(0, screen.width - 1)
        noise_y = random.randint(5, screen.height - 5)
        noise_char = random.choice(noise_chars)
        screen.print_at(noise_char, noise_x, noise_y)

def detect_collision_chaos(screen, frame: int) -> None:
    """
    Add visual noise at collision zones (simulated)
    """
    # Create random collision points
    collision_count = random.randint(2, 8)
    
    for _ in range(collision_count):
        if random.random() < 0.4:  # 40% chance of collision chaos
            collision_x = random.randint(15, screen.width - 15)
            collision_y = random.randint(10, screen.height - 10)
            
            # Create small chaos zone around collision point
            chaos_chars = ['▓', '▒', '░', '█', '▄', '▀']
            for dx in range(-2, 3):
                for dy in range(-1, 2):
                    cx, cy = collision_x + dx, collision_y + dy
                    if 0 <= cx < screen.width and 0 <= cy < screen.height:
                        if random.random() < 0.6:
                            screen.print_at(random.choice(chaos_chars), cx, cy)

# ============================================================================
# CORE MOVEMENT IMPLEMENTATION
# ============================================================================

def render_dada_collage(screen) -> None:
    """
    Main rendering function for Dada Collage movement
    
    Implements the visual characteristics and design principles of 1920s Dada:
    - Random scatter placement rejecting traditional composition
    - Chance operations determining element positioning
    - Anti-rational, chaotic visual organization
    - Multiple overlapping elements creating visual noise
    - Reproducible randomness using fixed seed
    
    Args:
        screen: Asciimatics Screen object for rendering
    """
    
    # Step 1: Setup screen with title
    setup_screen_with_title(screen, MOVEMENT_TITLE, MOVEMENT_PERIOD)
    
    # Step 2: Load required primers
    chaos_order = load_primer("chaos-vs-order")
    scramble_cat = load_primer("scramble-the-cat")
    
    # Step 3: Core movement implementation
    
    # Set reproducible random seed for consistent "chaos"
    random.seed(RANDOM_SEED)
    
    # Create chaotic scatter of chaos-vs-order elements
    create_dada_chaos_scatter(screen, chaos_order, CHAOS_SCATTER_COUNT)
    
    # Add chance operations with scrambled cats
    create_chance_operations(screen, scramble_cat)
    
    # Add anti-rational text scattered randomly
    add_anti_rational_text(screen)
    
    # Step 4: Add movement description  
    add_movement_description(screen, MOVEMENT_DESCRIPTION)
    
    # Step 5: Finalize and export
    finalize_and_export(screen, MOVEMENT_NAME, COLOR_SCHEME, SLEEP_DURATION)

def animate_dada_collage(screen) -> None:
    """
    Animated version of Dada Collage with continuous chance operations
    
    Creates a chaotic animation embodying Dada principles:
    - Frame-based seed variation for true randomness
    - Elements appearing/disappearing without rational pattern
    - Continuous chaos with collision effects and bursts
    - Anti-aesthetic animation rejecting smooth transitions
    """
    
    # Load primers once for animation
    chaos_order = load_primer("chaos-vs-order")
    scramble_cat = load_primer("scramble-the-cat")
    
    print(f"Starting Dada Collage Animation ({ANIMATION_FRAMES} frames)...")
    print("Press Ctrl+C to interrupt")
    
    try:
        for frame in range(ANIMATION_FRAMES):
            # Clear screen for new frame
            screen.clear()
            
            # Setup title (static element)
            setup_screen_with_title(screen, MOVEMENT_TITLE, MOVEMENT_PERIOD)
            
            # Vary chaos seed per frame for true randomness
            frame_seed = RANDOM_SEED + frame + random.randint(0, 10)
            random.seed(frame_seed)
            
            # Animated chaos elements
            animate_chaos_scatter(screen, chaos_order, frame)
            animate_chance_operations(screen, scramble_cat, frame)
            animate_anti_rational_text(screen, frame)
            
            # Random collision chaos
            detect_collision_chaos(screen, frame)
            
            # Chaos bursts at random intervals
            if random.random() < CHAOS_BURST_PROBABILITY:
                chaos_burst(screen, frame)
            
            # Static description (anchor point)
            add_movement_description(screen, MOVEMENT_DESCRIPTION)
            
            # Frame counter for debugging
            screen.print_at(f"Frame: {frame + 1}/{ANIMATION_FRAMES}", 2, screen.height - 2)
            
            screen.refresh()
            sleep(1.0 / ANIMATION_FPS)  # ~0.15 seconds per frame
            
    except KeyboardInterrupt:
        print("\nAnimation interrupted by user")
    
    # Export final frame
    print(f"\nExporting final animation frame...")
    finalize_and_export(screen, f"{MOVEMENT_NAME}_animated", COLOR_SCHEME, 0)

# ============================================================================
# STANDALONE EXECUTION
# ============================================================================

def main():
    """Main function for standalone execution"""
    import sys
    
    # Check for animation flag
    animate_mode = "--animate" in sys.argv or "-a" in sys.argv
    
    try:
        if animate_mode:
            print(f"🎬 {MOVEMENT_TITLE} - Animation Mode")
            print("=" * 50)
            print("Embodying Dada principles through chaotic animation:")
            print("• Continuous chance operations")
            print("• Anti-rational element positioning") 
            print("• Random collision chaos and bursts")
            print("• No smooth transitions (anti-aesthetic)")
            print(f"• {ANIMATION_FRAMES} frames at {ANIMATION_FPS:.1f} FPS")
            print("\nPress Ctrl+C to stop animation early")
            print("-" * 50)
            Screen.wrapper(animate_dada_collage)
            print(f"\n🎭 {MOVEMENT_TITLE} animation complete!")
            print(f"Check outputs/ folder for {MOVEMENT_NAME}_animated.txt and {MOVEMENT_NAME}_animated.png")
        else:
            print(f"🖼️ {MOVEMENT_TITLE} - Static Mode")
            print("Add '--animate' or '-a' flag for chaotic animation")
            Screen.wrapper(render_dada_collage)
            print(f"\n{MOVEMENT_TITLE} rendering complete!")
            print(f"Check outputs/ folder for {MOVEMENT_NAME}.txt and {MOVEMENT_NAME}.png")
    except KeyboardInterrupt:
        mode_text = "animation" if animate_mode else "rendering"
        print(f"\n{MOVEMENT_TITLE} {mode_text} interrupted by user")
    except Exception as e:
        mode_text = "animation" if animate_mode else "rendering"
        print(f"Error during {MOVEMENT_TITLE} {mode_text}: {e}")

if __name__ == "__main__":
    main()

# ============================================================================
# LLM TRAINING NOTES
# ============================================================================

"""
This script demonstrates:

1. **Movement-Specific Techniques**:
   - Reproducible randomness using fixed seed (random.seed(42))
   - Random scatter algorithms with bounded constraints
   - Chance operations determining composition
   - Fragment-based placement (using portions of primers)
   - Simulated transparency through probabilistic character placement
   - **NEW: Frame-based animation with continuous chaos**
   - **NEW: Anti-rational animation rejecting smooth transitions**

2. **ASCII Art Patterns**:
   - Anti-grid composition rejecting traditional layout
   - Multiple overlapping elements creating visual complexity
   - Random positioning algorithms with safety boundaries
   - Controlled chaos - random but reproducible results
   - Fragment and overlay techniques
   - **NEW: Animated element lifecycle (appear/disappear cycles)**
   - **NEW: Collision chaos and screen-wide noise bursts**

3. **Animation Techniques**:
   - **Frame-based seed variation for true randomness per frame**
   - **Element blinking (random appearance/disappearance)**
   - **Variable fragment sizes and positions each frame**
   - **Staggered appearance timing for different elements**
   - **Random transparency effects creating overlapping chaos**
   - **Text corruption and character substitution**
   - **Chaos burst effects (30% chance per frame)**
   - **Collision detection with visual noise generation**

4. **Code Structure**:
   - Separation of chaos generation functions
   - Configuration constants for reproducible randomness
   - Multiple randomization layers (position, content, transparency)
   - Anti-design as deliberate design choice
   - **NEW: Dual-mode execution (static vs animated)**
   - **NEW: Modular animation functions for reusability**
   - **NEW: Command-line animation toggle (--animate flag)**

5. **Historical Accuracy**:
   - Reflects authentic Dada principles of chance and anti-rationality
   - Random placement mirrors cut-up and collage techniques
   - Multiple overlapping elements like physical Dada collages
   - Rejection of traditional compositional harmony
   - Embraces chaos as creative methodology
   - **NEW: Animation embodies Dada's rejection of aesthetic beauty**
   - **NEW: Continuous chaos mirrors Dada performance art spontaneity**

Expected Output (Static Mode):
- Random scatter of "chaos-vs-order" primer fragments across screen
- Multiple "scramble-the-cat" elements placed via chance operations
- Anti-rational words (ANTI, ART, RATIONAL, etc.) scattered randomly
- Overlapping elements creating visual chaos and complexity
- Terminal green-on-black color scheme emphasizing raw digital aesthetic
- No traditional grid or alignment - pure chance-based composition

Expected Output (Animation Mode - use --animate flag):
- **60 frames of continuous chaotic animation at 6.7 FPS**
- **Elements randomly appear/disappear each frame (no smooth transitions)**
- **Variable fragment sizes and positions creating constant flux**
- **Scramble cats blinking in/out with random transparency levels**
- **Anti-rational text with occasional corruption and character substitution**
- **Random chaos bursts (30% chance per frame) creating screen-wide noise**
- **Collision zones with visual static and noise effects**
- **Staggered element timing - some appear later in animation sequence**
- **Frame counter showing animation progress**
- **Final frame exported as static image**

For LLM Training:
- Focus on controlled randomness - chaos that can be reproduced
- Note how random.seed() creates consistent "random" results for testing
- Understand anti-design principles as deliberate rejection of order
- Learn fragment-based composition techniques
- Observe how multiple randomization layers create complex chaos
- See how chance operations can be algorithmic and systematic
- Understand the paradox of programming randomness (controlled chance)
- **NEW: Study frame-based animation without smooth interpolation**
- **NEW: Learn how to create anti-aesthetic animation (deliberately jarring)**
- **NEW: Understand element lifecycle management in chaotic systems**
- **NEW: Observe how randomness can be layered (position + content + timing)**
- **NEW: See dual-mode script architecture (static vs animated execution)**
- **NEW: Study collision detection and chaos amplification techniques**

Usage Examples:
```bash
# Static Dada collage
python dada_collage.py

# Animated chaotic Dada collage  
python dada_collage.py --animate
python dada_collage.py -a
```
"""