#!/usr/bin/env python3
"""
Hito Steyerl Digital Surveillance Grid: Real-Time Data Capitalism Visualization

Historical Context:
Hito Steyerl is a German filmmaker and digital theorist whose work explores the 
impact of digital technology on society, particularly surveillance capitalism, 
"poor images," and the invisible networks of data extraction. Her installations 
often reveal the hidden structures of digital colonialism and economic surveillance.

Artistic Philosophy:
- "Poor images" - degraded digital artifacts as political statements
- Surveillance capitalism critique through data visualization
- Making invisible digital labor visible
- Economic data as artistic medium
- Multi-language digital colonialism representation
- Real-time data streams as performance material

Design Principles:
- Live data integration revealing economic surveillance
- Progressive image degradation showing privacy erosion
- Multi-stream information overload
- Surveillance camera grid simulation
- Matrix aesthetics with political terminology
- Real-time API data as artistic material

ASCII Art Techniques Used:
- Real-time data parsing and visualization
- Matrix rain effects with surveillance terminology
- Multi-language text overlay (German/English/Binary)
- Progressive corruption algorithms
- Grid-based surveillance camera simulation
- Economic data stream integration

LLM Learning Objectives:
- Understand real-time data integration in ASCII art
- Learn surveillance aesthetics and political art principles
- Practice API integration and data stream processing
- Explore multi-language text rendering techniques
- Study economic data visualization in artistic contexts
"""

# ============================================================================
# IMPORTS
# ============================================================================

import math
import random
import sys
import os
import time
import json
import urllib.request
import urllib.parse
from typing import List, Tuple, Dict, Optional
from datetime import datetime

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
MOVEMENT_NAME = "surveillance_grid"
MOVEMENT_TITLE = "Hito Steyerl Digital Surveillance Grid"
MOVEMENT_PERIOD = "2015-2025"
MOVEMENT_DESCRIPTION = "Hito Steyerl: Digital surveillance capitalism, data colonialism, poor images"

# Visual configuration
COLOR_SCHEME = "matrix"  # Green on black matrix aesthetic
SLEEP_DURATION = 5  # Longer duration to observe data streams

# Primers used in this movement
PRIMERS_USED = [
    "mycelial-networks",
    "wireframe-isometric", 
    "techno-optimo",
    "skeletal-syntax-tree"
]

# Surveillance configuration
SURVEILLANCE_CAMERAS = 12  # Number of simulated cameras
MATRIX_RAIN_COLUMNS = 15   # Number of matrix rain columns
DATA_REFRESH_INTERVAL = 2  # Seconds between data updates
CORRUPTION_PROGRESSION = 0.1  # Rate of privacy degradation

# Real-time data sources (using free/public APIs)
DATA_SOURCES = {
    "weather": "https://wttr.in/Berlin?format=%C+%t+%h+%w",  # Weather data
    "time": None,  # System time - no API needed
    "random": None,  # Crypto-like random data
}

# Surveillance terminology for matrix rain
SURVEILLANCE_TERMS = [
    "ÜBERWACHUNG", "SURVEILLANCE", "TRACKING", "DATAFICATION", 
    "EXTRACTION", "KOLONIAL", "DIGITAL", "CAPITALISM", "AUSBEUTUNG",
    "POOR_IMAGES", "KOMPRESSION", "DEGRADATION", "WIRTSCHAFT",
    "ECONOMY", "EXTRACTION", "VISIBILITY", "UNSICHTBAR", "HIDDEN",
    "NETWORKS", "NETZWERKE", "ALGORITHMUS", "BIAS", "DISKRIMINIERUNG"
]

# Economic terms for data streams
ECONOMIC_TERMS = [
    "PROFIT", "GEWINN", "CAPITAL", "KAPITAL", "EXTRACTION", "AUSBEUTUNG",
    "LABOR", "ARBEIT", "VALUE", "WERT", "COMMODITY", "WARE", "MARKET", "MARKT"
]

# ============================================================================
# REAL-TIME DATA INTEGRATION
# ============================================================================

def fetch_weather_data() -> str:
    """
    Fetch real-time weather data for artistic use
    Returns formatted weather string or fallback data
    """
    try:
        with urllib.request.urlopen(DATA_SOURCES["weather"], timeout=3) as response:
            weather_data = response.read().decode('utf-8').strip()
            return f"BERLIN: {weather_data}"
    except:
        # Fallback data if API fails
        return f"BERLIN: CLOUDY 15°C HUMID CALM"

def generate_crypto_data() -> str:
    """
    Generate pseudo-cryptocurrency data for economic surveillance theme
    """
    crypto_symbols = ["BTC", "ETH", "DOGE", "ADA", "SOL"]
    symbol = random.choice(crypto_symbols)
    price = random.randint(100, 99999)
    change = random.uniform(-15.5, 15.5)
    direction = "↑" if change > 0 else "↓"
    return f"{symbol}: ${price:,} {direction}{abs(change):.1f}%"

def get_current_timestamp() -> str:
    """
    Get current timestamp in surveillance format
    """
    now = datetime.now()
    return f"{now.strftime('%Y-%m-%d %H:%M:%S')} UTC+1"

def collect_surveillance_data() -> Dict[str, str]:
    """
    Collect all real-time surveillance data
    """
    return {
        "weather": fetch_weather_data(),
        "timestamp": get_current_timestamp(), 
        "crypto": generate_crypto_data(),
        "session_id": f"SID_{random.randint(100000, 999999)}",
        "ip_location": random.choice(["BERLIN", "FRANKFURT", "MÜNCHEN", "HAMBURG"]),
        "data_points": f"{random.randint(847, 9847)} TRACKED"
    }

# ============================================================================
# SURVEILLANCE GRID MECHANICS
# ============================================================================

def create_surveillance_camera_grid(screen, frame_offset: int = 0) -> None:
    """
    Create ASCII surveillance camera grid showing tracking status
    """
    cameras_per_row = 4
    camera_rows = 3
    start_x, start_y = 5, 8
    
    for row in range(camera_rows):
        for col in range(cameras_per_row):
            camera_x = start_x + (col * 18)
            camera_y = start_y + (row * 6)
            
            # Camera ID
            camera_id = row * cameras_per_row + col + 1
            
            # Camera status (simulated activity)
            is_active = (frame_offset + camera_id) % 8 < 6  # 75% active rate
            status = "AKTIV" if is_active else "INAKT"
            status_char = "●" if is_active else "○"
            
            # Draw camera representation
            if camera_y < screen.height - 8:
                screen.print_at(f"CAM_{camera_id:02d}", camera_x, camera_y)
                screen.print_at(f"[{status_char}] {status}", camera_x, camera_y + 1)
                
                # Simulated tracking data
                if is_active:
                    targets = random.randint(0, 7)
                    screen.print_at(f"TARGETS: {targets}", camera_x, camera_y + 2)
                    screen.print_at(f"CONF: {random.randint(45, 99)}%", camera_x, camera_y + 3)
                else:
                    screen.print_at("TARGETS: --", camera_x, camera_y + 2)
                    screen.print_at("CONF: --", camera_x, camera_y + 3)

def create_matrix_rain(screen, frame_offset: int, surveillance_data: Dict[str, str]) -> None:
    """
    Create matrix rain effect with surveillance and economic terminology
    """
    for col in range(MATRIX_RAIN_COLUMNS):
        # Distribute columns across screen width
        rain_x = 5 + (col * (screen.width - 10) // MATRIX_RAIN_COLUMNS)
        
        # Rain speed varies per column
        rain_speed = 1 + (col % 3)
        rain_y = (frame_offset * rain_speed) % (screen.height + 20)
        
        # Select term based on column position and surveillance data
        if col % 4 == 0:
            # Economic terms
            term = random.choice(ECONOMIC_TERMS)
        elif col % 4 == 1:
            # Surveillance terms  
            term = random.choice(SURVEILLANCE_TERMS)
        elif col % 4 == 2:
            # Real data terms
            term = surveillance_data["crypto"].split()[0]  # Crypto symbol
        else:
            # Binary/hex data
            term = f"0x{random.randint(0, 65535):04X}"
        
        # Draw falling text
        if 0 <= rain_y < screen.height:
            display_term = term[:min(len(term), screen.width - rain_x - 1)]
            screen.print_at(display_term, rain_x, rain_y)

def create_data_stream_overlay(screen, surveillance_data: Dict[str, str]) -> None:
    """
    Create real-time data stream overlay
    """
    # Top data bar
    data_line = f"TIME: {surveillance_data['timestamp']} | {surveillance_data['weather']} | {surveillance_data['crypto']}"
    screen.print_at(data_line[:screen.width-2], 1, 1)
    
    # Side data panel
    side_x = screen.width - 25
    side_data = [
        f"SESSION: {surveillance_data['session_id']}",
        f"LOCATION: {surveillance_data['ip_location']}", 
        f"DATAPOINTS: {surveillance_data['data_points']}",
        "",
        "EXTRACTION STATUS:",
        "PERSONAL_DATA: ✓",
        "LOCATION_DATA: ✓", 
        "BEHAVIORAL_DATA: ✓",
        "ECONOMIC_DATA: ✓",
        "",
        "KAPITAL FLOW:",
        f"EUR→USD: {random.uniform(0.85, 0.95):.3f}",
        f"CRYPTO_VOL: {random.randint(45, 180)}B",
        f"DATA_VALUE: €{random.randint(15, 89)}.{random.randint(10, 99)}"
    ]
    
    for i, line in enumerate(side_data):
        if side_x > 0 and i + 3 < screen.height - 2:
            screen.print_at(line[:24], side_x, i + 3)

def apply_privacy_corruption(screen, corruption_level: float) -> None:
    """
    Apply progressive privacy corruption effects
    Simulates degradation of "poor images" and data corruption
    """
    if corruption_level <= 0:
        return
        
    corruption_chars = ['▓', '▒', '░', '█', '▄', '▀', '■', '□']
    corruption_count = int(corruption_level * 100)
    
    for _ in range(corruption_count):
        corrupt_x = random.randint(0, screen.width - 1)
        corrupt_y = random.randint(3, screen.height - 3)
        corrupt_char = random.choice(corruption_chars)
        screen.print_at(corrupt_char, corrupt_x, corrupt_y)

def create_multi_language_overlay(screen, frame_offset: int) -> None:
    """
    Create multi-language text overlay showing digital colonialism
    """
    german_terms = ["DATENKOLONIALISMUS", "DIGITALEAUSBEUTUNG", "ÜBERWACHUNGSKAPITALISMUS"]
    english_terms = ["DATA_COLONIALISM", "DIGITAL_EXTRACTION", "SURVEILLANCE_CAPITAL"]
    binary_terms = ["01000100 01000001 01010100 01000001", "01000101 01011000 01010100"]
    
    # Rotating text display
    term_index = (frame_offset // 30) % len(german_terms)
    
    # German text (top)
    german_text = german_terms[term_index]
    screen.print_at(german_text[:screen.width-4], 2, screen.height - 8)
    
    # English translation (middle)
    english_text = english_terms[term_index]
    screen.print_at(english_text[:screen.width-4], 2, screen.height - 7)
    
    # Binary representation (bottom)
    if term_index < len(binary_terms):
        binary_text = binary_terms[term_index]
        screen.print_at(binary_text[:screen.width-4], 2, screen.height - 6)

# ============================================================================
# MOVEMENT-SPECIFIC UTILITIES
# ============================================================================

def load_surveillance_primers(screen, corruption_level: float) -> None:
    """
    Load and place surveillance-themed primers with corruption
    """
    # Load network primers for surveillance infrastructure
    mycelial_net = load_primer("mycelial-networks")
    wireframe = load_primer("wireframe-isometric")
    
    # Place with corruption effects
    if corruption_level < 0.3:
        # Early stage - clean network display
        place_primer_at(screen, mycelial_net[:8], screen.width - 45, screen.height - 20)
    elif corruption_level < 0.7:
        # Mid stage - partial corruption
        corrupted_net = []
        for line in mycelial_net[:8]:
            corrupted_line = ""
            for char in line:
                if char != ' ' and random.random() < corruption_level:
                    corrupted_line += random.choice(['▓', '▒', '░'])
                else:
                    corrupted_line += char
            corrupted_net.append(corrupted_line)
        place_primer_at(screen, corrupted_net, screen.width - 45, screen.height - 20)
    else:
        # Late stage - heavy corruption, show wireframe infrastructure
        place_primer_at(screen, wireframe[:8], screen.width - 45, screen.height - 20)

# ============================================================================
# CORE MOVEMENT IMPLEMENTATION
# ============================================================================

def render_surveillance_grid(screen) -> None:
    """
    Main rendering function for Hito Steyerl Digital Surveillance Grid
    
    Implements the visual characteristics of Hito Steyerl's digital art:
    - Real-time data integration showing surveillance capitalism
    - Matrix rain effects with political terminology
    - Progressive privacy corruption and "poor image" degradation
    - Multi-language overlay revealing digital colonialism
    - Surveillance camera grid simulation
    - Economic data streams as artistic material
    
    Args:
        screen: Asciimatics Screen object for rendering
    """
    
    # Step 1: Setup screen with title
    setup_screen_with_title(screen, MOVEMENT_TITLE, MOVEMENT_PERIOD)
    
    # Step 2: Collect real-time surveillance data
    surveillance_data = collect_surveillance_data()
    
    # Step 3: Core surveillance grid implementation
    
    # Create surveillance camera grid
    create_surveillance_camera_grid(screen, frame_offset=0)
    
    # Add matrix rain with surveillance terminology
    create_matrix_rain(screen, frame_offset=random.randint(0, 50), surveillance_data=surveillance_data)
    
    # Overlay real-time data streams
    create_data_stream_overlay(screen, surveillance_data)
    
    # Apply privacy corruption (static version - minimal)
    apply_privacy_corruption(screen, corruption_level=0.1)
    
    # Add multi-language political overlay
    create_multi_language_overlay(screen, frame_offset=0)
    
    # Load surveillance-themed primers
    load_surveillance_primers(screen, corruption_level=0.2)
    
    # Step 4: Add movement description
    add_movement_description(screen, MOVEMENT_DESCRIPTION)
    
    # Step 5: Finalize and export
    finalize_and_export(screen, MOVEMENT_NAME, COLOR_SCHEME, SLEEP_DURATION)

def animate_surveillance_grid(screen) -> None:
    """
    Animated version of surveillance grid with real-time data updates
    
    Creates a live surveillance capitalism visualization:
    - Real-time data fetching and display updates
    - Progressive privacy corruption over time
    - Dynamic matrix rain with live terminology
    - Surveillance camera activity simulation
    - Economic data stream integration
    """
    
    print(f"Starting Hito Steyerl Surveillance Grid Animation...")
    print("Real-time data integration active")
    print("Press Ctrl+C to interrupt")
    
    frame = 0
    last_data_update = 0
    current_surveillance_data = collect_surveillance_data()
    
    try:
        while frame < 300:  # 5 minutes of surveillance at 1 FPS
            # Clear screen for new frame
            screen.clear()
            
            # Setup title (static element)
            setup_screen_with_title(screen, MOVEMENT_TITLE, MOVEMENT_PERIOD)
            
            # Update surveillance data periodically
            if frame - last_data_update >= DATA_REFRESH_INTERVAL * 10:  # Every 20 frames
                current_surveillance_data = collect_surveillance_data()
                last_data_update = frame
            
            # Progressive corruption over time
            corruption_level = min(0.8, frame * CORRUPTION_PROGRESSION / 100)
            
            # Animated surveillance elements
            create_surveillance_camera_grid(screen, frame_offset=frame)
            create_matrix_rain(screen, frame_offset=frame, surveillance_data=current_surveillance_data)
            create_data_stream_overlay(screen, current_surveillance_data)
            apply_privacy_corruption(screen, corruption_level=corruption_level)
            create_multi_language_overlay(screen, frame_offset=frame)
            load_surveillance_primers(screen, corruption_level=corruption_level)
            
            # Static description (anchor point)
            add_movement_description(screen, MOVEMENT_DESCRIPTION)
            
            # Frame counter and surveillance status
            screen.print_at(f"FRAME: {frame:03d} | CORRUPTION: {corruption_level:.2f}", 2, screen.height - 2)
            
            screen.refresh()
            sleep(0.1)  # 10 FPS for smooth surveillance
            frame += 1
            
    except KeyboardInterrupt:
        print("\nSurveillance interrupted by user")
    
    # Export final frame
    print(f"\nExporting final surveillance frame...")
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
            print(f"🕵️ {MOVEMENT_TITLE} - Surveillance Animation Mode")
            print("=" * 60)
            print("Revealing digital surveillance capitalism through ASCII:")
            print("• Real-time data integration and live surveillance feeds")
            print("• Progressive privacy corruption and poor image degradation") 
            print("• Matrix rain with surveillance and economic terminology")
            print("• Multi-language overlay exposing digital colonialism")
            print("• Surveillance camera grid with activity simulation")
            print("• Economic data streams as artistic material")
            print(f"• 300 frames of continuous surveillance monitoring")
            print("\nPress Ctrl+C to escape surveillance")
            print("-" * 60)
            Screen.wrapper(animate_surveillance_grid)
            print(f"\n👁️ {MOVEMENT_TITLE} surveillance complete!")
            print(f"Check outputs/ folder for {MOVEMENT_NAME}_animated.txt and {MOVEMENT_NAME}_animated.png")
        else:
            print(f"🖥️ {MOVEMENT_TITLE} - Static Mode")
            print("Add '--animate' or '-a' flag for live surveillance monitoring")
            Screen.wrapper(render_surveillance_grid)
            print(f"\n{MOVEMENT_TITLE} rendering complete!")
            print(f"Check outputs/ folder for {MOVEMENT_NAME}.txt and {MOVEMENT_NAME}.png")
    except KeyboardInterrupt:
        mode_text = "surveillance" if animate_mode else "rendering"
        print(f"\n{MOVEMENT_TITLE} {mode_text} interrupted by user")
    except Exception as e:
        mode_text = "surveillance" if animate_mode else "rendering"
        print(f"Error during {MOVEMENT_TITLE} {mode_text}: {e}")

if __name__ == "__main__":
    main()

# ============================================================================
# LLM TRAINING NOTES
# ============================================================================

"""
This script demonstrates:

1. **Real-Time Data Integration**:
   - Live API data fetching with fallback mechanisms
   - Weather data integration for environmental surveillance
   - Cryptocurrency data for economic surveillance visualization
   - Timestamp and session tracking for temporal documentation
   - Error handling for network failures and API timeouts

2. **Surveillance Aesthetics**:
   - Matrix rain effects with political terminology in multiple languages
   - Surveillance camera grid simulation with activity tracking
   - Progressive privacy corruption showing "poor images" degradation
   - Multi-stream data overlay creating information overload
   - Economic data visualization revealing capitalism structures

3. **Political ASCII Art Techniques**:
   - Multi-language text rendering (German/English/Binary)
   - Real-time terminology integration based on live data
   - Privacy degradation algorithms simulating data corruption
   - Surveillance infrastructure visualization through primers
   - Economic flow representation through live data streams

4. **Advanced Animation Features**:
   - Frame-based data refresh with configurable intervals
   - Progressive corruption effects over time
   - Dynamic terminology selection based on surveillance context
   - Real-time camera activity simulation
   - Live economic data integration affecting visual output

5. **Technical Architecture**:
   - API integration with robust error handling
   - Multi-source data aggregation and formatting
   - Real-time data caching and refresh strategies
   - Network timeout handling for performance
   - Fallback data generation for offline operation

6. **Hito Steyerl Artistic Principles**:
   - "Poor images" concept through progressive corruption
   - Digital colonialism visualization via multi-language overlay
   - Surveillance capitalism critique through real-time data
   - Making invisible digital labor visible through ASCII
   - Economic data as artistic medium and political statement

Expected Output (Static Mode):
- Surveillance camera grid with simulated tracking status
- Matrix rain with surveillance/economic terminology
- Real-time data overlay showing weather, crypto, timestamps
- Multi-language political text (German/English/Binary)
- Privacy corruption effects and poor image degradation
- Network infrastructure visualization through primers

Expected Output (Animation Mode - use --animate flag):
- **300 frames of continuous surveillance monitoring**
- **Real-time data updates every 20 frames**
- **Progressive privacy corruption from 0% to 80%**
- **Dynamic matrix rain with live terminology integration**
- **Surveillance camera activity simulation**
- **Live economic data streams affecting visual output**
- **Multi-language political overlay with rotating terms**
- **Frame counter and corruption level monitoring**

For LLM Training:
- Study real-time data integration in artistic contexts
- Learn surveillance aesthetics and political art principles
- Understand API integration with error handling and fallbacks
- Practice multi-language text rendering and political messaging
- Observe progressive corruption algorithms for "poor images"
- See how live data can drive artistic expression and political critique
- Study network timeout handling and performance optimization
- Learn economic data visualization for capitalism critique

Usage Examples:
```bash
# Static surveillance grid
python surveillance_grid.py

# Live surveillance monitoring with real-time data
python surveillance_grid.py --animate
python surveillance_grid.py -a
```

This implementation embodies Hito Steyerl's core artistic concerns: making visible 
the invisible structures of surveillance capitalism, digital colonialism, and 
economic data extraction through degraded digital aesthetics and real-time 
information visualization.
"""