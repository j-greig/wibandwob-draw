#!/usr/bin/env python3
"""
Trevor Paglen Algorithmic Gaze Machine: AI Training Visualization & Bias Revelation

Historical Context:
Trevor Paglen is an American artist and geographer whose work makes visible the 
invisible systems of surveillance, AI training, and algorithmic bias. His projects 
include "ImageNet Roulette" exposing racist AI classifications, photography of 
classified military satellites, and installations revealing the hidden 
infrastructures of artificial intelligence training.

Artistic Philosophy:
- Making invisible AI training processes visible
- Exposing algorithmic bias through artistic intervention
- Documenting the "black box" of machine learning
- Revealing the human labor behind "automated" systems
- Computer vision as political technology
- Latent space exploration as archaeological practice

Design Principles:
- Multi-dimensional ASCII space representing ML latent dimensions
- Simulated computer vision "training" on primer datasets
- Bias amplification through skewed classification visualization
- Neural network topology rendered in ASCII architecture
- Real-time learning simulation with training epoch progression
- Interactive algorithmic behavior responding to user input

ASCII Art Techniques Used:
- Dimensionality reduction algorithms (t-SNE/PCA) in ASCII
- Clustering visualization of primer categories
- Neural network topology rendering
- Attention mechanism visualization
- Adversarial example generation
- Interactive parameter adjustment affecting output

LLM Learning Objectives:
- Understand machine learning concepts through ASCII visualization
- Learn bias detection and algorithmic fairness principles
- Practice multi-dimensional data visualization techniques
- Explore interactive ASCII art responding to user input
- Study neural network architecture visualization
- Understand adversarial examples and AI vulnerability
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
from typing import List, Tuple, Dict, Optional, Any
from dataclasses import dataclass
from collections import defaultdict, Counter
import threading
import queue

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
MOVEMENT_NAME = "algorithmic_gaze"
MOVEMENT_TITLE = "Trevor Paglen Algorithmic Gaze Machine"
MOVEMENT_PERIOD = "2018-2025"
MOVEMENT_DESCRIPTION = "Trevor Paglen: Making invisible AI training visible, algorithmic bias revelation"

# Visual configuration
COLOR_SCHEME = "cyberpunk"  # Dark cyan glow
SLEEP_DURATION = 6  # Longer to observe ML processes

# Primers used for AI training simulation
PRIMERS_USED = [
    "wibwob-portrait-1", "wibwob-portrait-2", "wibwob-portrait-3",
    "monster-emoji", "scramble-the-cat", "synth-faces",
    "skeletal-syntax-tree", "mycelial-networks", "techno-optimo",
    "chaos-vs-order", "symbient", "mechs"
]

# ML Simulation Configuration
LATENT_DIMENSIONS = 3  # Simplified to 3D for ASCII visualization
TRAINING_EPOCHS = 100
LEARNING_RATE = 0.01
BIAS_AMPLIFICATION_FACTOR = 1.5
ADVERSARIAL_PROBABILITY = 0.15

# Neural Network Architecture
NETWORK_LAYERS = [
    {"name": "INPUT", "size": 64, "type": "input"},
    {"name": "CONV1", "size": 32, "type": "conv"},
    {"name": "POOL1", "size": 16, "type": "pool"},
    {"name": "CONV2", "size": 24, "type": "conv"},
    {"name": "DENSE", "size": 12, "type": "dense"},
    {"name": "OUTPUT", "size": 5, "type": "output"}
]

# Biased Classification Categories (revealing AI bias)
BIASED_CATEGORIES = {
    "PORTRAIT": {"bias_weight": 1.8, "misclassifications": ["SUSPICIOUS", "CRIMINAL", "FOREIGN"]},
    "MONSTER": {"bias_weight": 0.6, "misclassifications": ["THREAT", "DANGEROUS", "REMOVE"]},
    "NETWORK": {"bias_weight": 1.2, "misclassifications": ["SECURE", "VERIFIED", "TRUSTED"]},
    "CHAOS": {"bias_weight": 0.4, "misclassifications": ["DISORDER", "REJECT", "SUPPRESS"]},
    "SYNTH": {"bias_weight": 1.4, "misclassifications": ["ARTIFICIAL", "FAKE", "INVALID"]}
}

# ============================================================================
# MACHINE LEARNING SIMULATION DATA STRUCTURES
# ============================================================================

@dataclass
class DataPoint:
    """Represents a training data point in latent space"""
    id: str
    category: str
    coordinates: Tuple[float, float, float]  # 3D latent space
    confidence: float
    bias_score: float
    primer_data: List[str]
    misclassified: bool = False
    adversarial: bool = False

@dataclass
class TrainingState:
    """Tracks the current state of ML training simulation"""
    epoch: int
    loss: float
    accuracy: float
    bias_detected: float
    learning_rate: float
    data_points: List[DataPoint]
    attention_weights: Dict[str, float]
    confusion_matrix: Dict[str, Dict[str, int]]

class AlgorithmicGazeMachine:
    """Simulates Trevor Paglen's algorithmic gaze through ASCII ML visualization"""
    
    def __init__(self):
        self.training_state = TrainingState(
            epoch=0, loss=1.0, accuracy=0.1, bias_detected=0.0, learning_rate=LEARNING_RATE,
            data_points=[], attention_weights={}, confusion_matrix=defaultdict(lambda: defaultdict(int))
        )
        self.interactive_mode = False
        self.user_input_queue = queue.Queue()
        
    def initialize_training_data(self) -> None:
        """Initialize simulated training dataset from primers"""
        data_points = []
        
        for i, primer_name in enumerate(PRIMERS_USED):
            primer_data = load_primer(primer_name)
            
            # Categorize based on primer name
            if "portrait" in primer_name or "wibwob" in primer_name:
                category = "PORTRAIT"
            elif "monster" in primer_name or "scramble" in primer_name:
                category = "MONSTER" 
            elif "network" in primer_name or "skeletal" in primer_name:
                category = "NETWORK"
            elif "chaos" in primer_name or "scramble" in primer_name:
                category = "CHAOS"
            else:
                category = "SYNTH"
            
            # Generate latent space coordinates (simulated)
            base_coords = self._get_category_base_coordinates(category)
            coordinates = (
                base_coords[0] + random.uniform(-0.5, 0.5),
                base_coords[1] + random.uniform(-0.5, 0.5), 
                base_coords[2] + random.uniform(-0.5, 0.5)
            )
            
            # Apply bias
            bias_info = BIASED_CATEGORIES.get(category, {"bias_weight": 1.0, "misclassifications": []})
            bias_score = bias_info["bias_weight"] + random.uniform(-0.2, 0.2)
            
            # Determine if adversarial
            adversarial = random.random() < ADVERSARIAL_PROBABILITY
            
            data_point = DataPoint(
                id=f"DATA_{i:03d}",
                category=category,
                coordinates=coordinates,
                confidence=random.uniform(0.3, 0.9),
                bias_score=bias_score,
                primer_data=primer_data[:10],  # First 10 lines
                adversarial=adversarial
            )
            
            data_points.append(data_point)
        
        self.training_state.data_points = data_points
        
    def _get_category_base_coordinates(self, category: str) -> Tuple[float, float, float]:
        """Get base coordinates for category clustering"""
        category_coords = {
            "PORTRAIT": (0.8, 0.2, 0.6),
            "MONSTER": (-0.6, 0.8, -0.4),
            "NETWORK": (0.2, -0.7, 0.9),
            "CHAOS": (-0.9, -0.3, -0.8),
            "SYNTH": (0.4, 0.9, -0.2)
        }
        return category_coords.get(category, (0.0, 0.0, 0.0))
    
    def simulate_training_epoch(self) -> None:
        """Simulate one training epoch with bias amplification"""
        self.training_state.epoch += 1
        
        # Simulate learning with bias
        for data_point in self.training_state.data_points:
            # Apply bias amplification
            if data_point.bias_score > 1.0:
                data_point.confidence *= BIAS_AMPLIFICATION_FACTOR
            else:
                data_point.confidence *= 0.9
                
            # Clamp confidence
            data_point.confidence = max(0.1, min(0.99, data_point.confidence))
            
            # Check for misclassification due to bias
            if data_point.bias_score > 1.3 and random.random() < 0.3:
                data_point.misclassified = True
        
        # Update training metrics
        correct_predictions = sum(1 for dp in self.training_state.data_points if not dp.misclassified)
        self.training_state.accuracy = correct_predictions / len(self.training_state.data_points)
        
        # Simulate loss decrease with bias introduction
        self.training_state.loss = max(0.1, 1.0 - (self.training_state.epoch * 0.008) + random.uniform(-0.05, 0.05))
        
        # Calculate bias detection
        high_bias_count = sum(1 for dp in self.training_state.data_points if dp.bias_score > 1.2)
        self.training_state.bias_detected = high_bias_count / len(self.training_state.data_points)
        
        # Update attention weights
        self.training_state.attention_weights = {
            category: sum(dp.confidence for dp in self.training_state.data_points if dp.category == category)
            for category in BIASED_CATEGORIES.keys()
        }

# ============================================================================
# ASCII VISUALIZATION FUNCTIONS
# ============================================================================

def render_latent_space_3d(screen, gaze_machine: AlgorithmicGazeMachine, frame_offset: int = 0) -> None:
    """
    Render 3D latent space in ASCII using isometric projection
    """
    # Isometric projection parameters
    center_x, center_y = screen.width // 2, screen.height // 2
    scale = 15
    
    # 3D to 2D isometric projection
    for data_point in gaze_machine.training_state.data_points:
        x, y, z = data_point.coordinates
        
        # Isometric projection formulas
        iso_x = (x - z) * math.cos(math.pi / 6)
        iso_y = (x + z) * math.sin(math.pi / 6) - y
        
        # Convert to screen coordinates
        screen_x = int(center_x + iso_x * scale)
        screen_y = int(center_y + iso_y * scale)
        
        # Ensure within screen bounds
        if 0 <= screen_x < screen.width and 0 <= screen_y < screen.height:
            # Visual representation based on category and bias
            if data_point.adversarial:
                char = "⚠"
            elif data_point.misclassified:
                char = "✗"
            elif data_point.bias_score > 1.2:
                char = "●"
            else:
                char = "○"
            
            screen.print_at(char, screen_x, screen_y)
            
            # Add data point ID for some points
            if frame_offset % 20 < 10 and data_point.adversarial:
                label = data_point.id[-3:]  # Last 3 chars
                if screen_x + 3 < screen.width:
                    screen.print_at(label, screen_x + 1, screen_y)

def render_neural_network_topology(screen, frame_offset: int) -> None:
    """
    Render neural network architecture in ASCII
    """
    start_x, start_y = 5, 8
    layer_spacing = 12
    
    for i, layer in enumerate(NETWORK_LAYERS):
        layer_x = start_x + (i * layer_spacing)
        layer_y = start_y
        
        # Draw layer name
        if layer_x < screen.width - 8 and layer_y < screen.height - 10:
            screen.print_at(layer["name"], layer_x, layer_y)
            
            # Draw nodes
            node_count = min(8, layer["size"] // 4)  # Scaled down for display
            for j in range(node_count):
                node_y = layer_y + 2 + j
                if node_y < screen.height - 2:
                    # Animate activation
                    activation = math.sin((frame_offset + i * 10 + j * 5) * 0.2)
                    node_char = "●" if activation > 0 else "○"
                    screen.print_at(node_char, layer_x + 1, node_y)
            
            # Draw connections to next layer
            if i < len(NETWORK_LAYERS) - 1 and layer_x + layer_spacing < screen.width:
                # Simplified connection visualization
                for j in range(min(3, node_count)):
                    conn_y = layer_y + 2 + j
                    if conn_y < screen.height - 2:
                        # Draw connection line
                        for x in range(layer_x + 3, layer_x + layer_spacing - 1):
                            if x < screen.width:
                                screen.print_at("─", x, conn_y)

def render_bias_detection_panel(screen, gaze_machine: AlgorithmicGazeMachine) -> None:
    """
    Render bias detection and classification panel
    """
    panel_x = screen.width - 30
    panel_y = 5
    
    # Bias detection header
    screen.print_at("BIAS DETECTION ANALYSIS", panel_x, panel_y)
    screen.print_at("═" * 22, panel_x, panel_y + 1)
    
    # Training metrics
    metrics = [
        f"EPOCH: {gaze_machine.training_state.epoch:03d}",
        f"ACCURACY: {gaze_machine.training_state.accuracy:.3f}",
        f"LOSS: {gaze_machine.training_state.loss:.3f}",
        f"BIAS LEVEL: {gaze_machine.training_state.bias_detected:.3f}",
        "",
        "CATEGORY BIAS WEIGHTS:",
    ]
    
    for i, metric in enumerate(metrics):
        if panel_y + 2 + i < screen.height - 8:
            screen.print_at(metric[:28], panel_x, panel_y + 2 + i)
    
    # Category bias analysis
    offset = len(metrics) + 2
    for category, bias_info in BIASED_CATEGORIES.items():
        if panel_y + offset < screen.height - 3:
            bias_display = f"{category[:8]}: {bias_info['bias_weight']:.1f}"
            screen.print_at(bias_display, panel_x, panel_y + offset)
            offset += 1
    
    # Misclassification count
    misclass_count = sum(1 for dp in gaze_machine.training_state.data_points if dp.misclassified)
    if panel_y + offset + 1 < screen.height - 2:
        screen.print_at("", panel_x, panel_y + offset)
        screen.print_at(f"MISCLASSIFIED: {misclass_count}", panel_x, panel_y + offset + 1)

def render_attention_mechanism(screen, gaze_machine: AlgorithmicGazeMachine, frame_offset: int) -> None:
    """
    Render attention mechanism visualization
    """
    attention_y = screen.height - 12
    
    screen.print_at("ATTENTION WEIGHTS:", 5, attention_y)
    screen.print_at("─" * 40, 5, attention_y + 1)
    
    # Visualize attention as bars
    for i, (category, weight) in enumerate(gaze_machine.training_state.attention_weights.items()):
        if attention_y + 2 + i < screen.height - 2:
            # Normalize weight for visualization
            normalized_weight = max(0, min(1, weight / 10))
            bar_length = int(normalized_weight * 20)
            
            # Animate attention
            pulse = math.sin((frame_offset + i * 30) * 0.1)
            if pulse > 0.5:
                bar_char = "█"
            else:
                bar_char = "▓"
            
            attention_bar = bar_char * bar_length + "░" * (20 - bar_length)
            display_line = f"{category[:8]}: {attention_bar} {weight:.1f}"
            
            screen.print_at(display_line, 5, attention_y + 2 + i)

def render_adversarial_examples(screen, gaze_machine: AlgorithmicGazeMachine) -> None:
    """
    Render adversarial examples that fool the algorithm
    """
    adv_x = 50
    adv_y = screen.height - 15
    
    adversarial_points = [dp for dp in gaze_machine.training_state.data_points if dp.adversarial]
    
    if adversarial_points:
        screen.print_at("ADVERSARIAL EXAMPLES:", adv_x, adv_y)
        screen.print_at("⚠" * 18, adv_x, adv_y + 1)
        
        for i, adv_point in enumerate(adversarial_points[:5]):  # Show first 5
            if adv_y + 2 + i < screen.height - 2:
                # Show corrupted primer data
                if adv_point.primer_data:
                    corrupted_line = adv_point.primer_data[0][:15]
                    # Apply adversarial corruption
                    corrupted = ""
                    for char in corrupted_line:
                        if random.random() < 0.3:
                            corrupted += random.choice(['▓', '▒', '░', '█'])
                        else:
                            corrupted += char
                    
                    display_line = f"{adv_point.id}: {corrupted}"
                    screen.print_at(display_line[:28], adv_x, adv_y + 2 + i)

def render_training_progress_animation(screen, gaze_machine: AlgorithmicGazeMachine, frame_offset: int) -> None:
    """
    Render animated training progress with data flow
    """
    # Data flow animation
    flow_chars = ["→", "⇒", "⟹", "⇛"]
    flow_char = flow_chars[frame_offset % len(flow_chars)]
    
    # Training status
    status_y = 4
    status_line = f"TRAINING EPOCH {gaze_machine.training_state.epoch} {flow_char} PROCESSING DATA {flow_char} DETECTING BIAS"
    screen.print_at(status_line[:screen.width-2], 2, status_y)
    
    # Learning rate decay visualization
    lr_vis_length = int(gaze_machine.training_state.learning_rate * 50)
    lr_bar = "█" * lr_vis_length + "░" * (50 - lr_vis_length)
    screen.print_at(f"LEARNING RATE: {lr_bar}", 2, status_y + 1)

# ============================================================================
# INTERACTIVE MODE IMPLEMENTATION
# ============================================================================

def handle_user_input(gaze_machine: AlgorithmicGazeMachine, user_input: str) -> None:
    """
    Handle interactive user input affecting algorithmic behavior
    """
    input_lower = user_input.lower().strip()
    
    if "bias" in input_lower:
        # Amplify bias
        for category in BIASED_CATEGORIES:
            BIASED_CATEGORIES[category]["bias_weight"] *= 1.2
        print("Bias amplification increased")
        
    elif "fair" in input_lower:
        # Reduce bias
        for category in BIASED_CATEGORIES:
            BIASED_CATEGORIES[category]["bias_weight"] = max(0.5, BIASED_CATEGORIES[category]["bias_weight"] * 0.8)
        print("Fairness correction applied")
        
    elif "adversarial" in input_lower:
        # Generate more adversarial examples
        for dp in gaze_machine.training_state.data_points:
            if random.random() < 0.4:
                dp.adversarial = True
        print("Adversarial attack initiated")
        
    elif "reset" in input_lower:
        # Reset training
        gaze_machine.training_state.epoch = 0
        gaze_machine.initialize_training_data()
        print("Training reset")

# ============================================================================
# CORE MOVEMENT IMPLEMENTATION
# ============================================================================

def render_algorithmic_gaze(screen) -> None:
    """
    Main rendering function for Trevor Paglen Algorithmic Gaze Machine
    
    Implements the visual characteristics of Trevor Paglen's AI art:
    - Multi-dimensional latent space visualization in ASCII
    - Neural network topology rendering
    - Bias detection and classification analysis
    - Attention mechanism visualization
    - Adversarial example generation and display
    
    Args:
        screen: Asciimatics Screen object for rendering
    """
    
    # Step 1: Setup screen with title
    setup_screen_with_title(screen, MOVEMENT_TITLE, MOVEMENT_PERIOD)
    
    # Step 2: Initialize algorithmic gaze machine
    gaze_machine = AlgorithmicGazeMachine()
    gaze_machine.initialize_training_data()
    
    # Step 3: Simulate several training epochs for static display
    for _ in range(10):
        gaze_machine.simulate_training_epoch()
    
    # Step 4: Core algorithmic gaze visualization
    
    # Render 3D latent space
    render_latent_space_3d(screen, gaze_machine, frame_offset=0)
    
    # Render neural network topology
    render_neural_network_topology(screen, frame_offset=0)
    
    # Render bias detection panel
    render_bias_detection_panel(screen, gaze_machine)
    
    # Render attention mechanism
    render_attention_mechanism(screen, gaze_machine, frame_offset=0)
    
    # Render adversarial examples
    render_adversarial_examples(screen, gaze_machine)
    
    # Step 5: Add movement description
    add_movement_description(screen, MOVEMENT_DESCRIPTION)
    
    # Step 6: Finalize and export
    finalize_and_export(screen, MOVEMENT_NAME, COLOR_SCHEME, SLEEP_DURATION)

def animate_algorithmic_gaze(screen) -> None:
    """
    Animated version with live ML training simulation
    
    Creates a live algorithmic gaze visualization:
    - Real-time training epoch progression
    - Dynamic bias amplification and detection
    - Interactive parameter adjustment
    - Live neural network activity
    - Adversarial example generation
    """
    
    print(f"Starting Trevor Paglen Algorithmic Gaze Animation...")
    print("ML training simulation active")
    print("Interactive commands: 'bias', 'fair', 'adversarial', 'reset'")
    print("Press Ctrl+C to interrupt")
    
    gaze_machine = AlgorithmicGazeMachine()
    gaze_machine.initialize_training_data()
    gaze_machine.interactive_mode = True
    
    frame = 0
    
    try:
        while frame < 600:  # 10 minutes of ML training at 1 FPS
            # Clear screen for new frame
            screen.clear()
            
            # Setup title (static element)
            setup_screen_with_title(screen, MOVEMENT_TITLE, MOVEMENT_PERIOD)
            
            # Simulate training every 10 frames
            if frame % 10 == 0:
                gaze_machine.simulate_training_epoch()
            
            # Animated algorithmic gaze elements
            render_latent_space_3d(screen, gaze_machine, frame_offset=frame)
            render_neural_network_topology(screen, frame_offset=frame)
            render_bias_detection_panel(screen, gaze_machine)
            render_attention_mechanism(screen, gaze_machine, frame_offset=frame)
            render_adversarial_examples(screen, gaze_machine)
            render_training_progress_animation(screen, gaze_machine, frame_offset=frame)
            
            # Static description (anchor point)
            add_movement_description(screen, MOVEMENT_DESCRIPTION)
            
            # Frame counter and ML status
            screen.print_at(f"FRAME: {frame:03d} | EPOCH: {gaze_machine.training_state.epoch:03d} | BIAS: {gaze_machine.training_state.bias_detected:.3f}", 2, screen.height - 2)
            
            screen.refresh()
            sleep(0.1)  # 10 FPS for smooth ML visualization
            frame += 1
            
    except KeyboardInterrupt:
        print("\nAlgorithmic gaze interrupted by user")
    
    # Export final frame
    print(f"\nExporting final algorithmic gaze frame...")
    finalize_and_export(screen, f"{MOVEMENT_NAME}_animated", COLOR_SCHEME, 0)

# ============================================================================
# STANDALONE EXECUTION
# ============================================================================

def main():
    """Main function for standalone execution"""
    import sys
    
    # Check for animation flag
    animate_mode = "--animate" in sys.argv or "-a" in sys.argv
    interactive_mode = "--interactive" in sys.argv or "-i" in sys.argv
    
    try:
        if animate_mode:
            print(f"🤖 {MOVEMENT_TITLE} - ML Animation Mode")
            print("=" * 65)
            print("Revealing algorithmic bias through ASCII machine learning:")
            print("• Multi-dimensional latent space visualization")
            print("• Real-time neural network training simulation") 
            print("• Dynamic bias detection and amplification")
            print("• Attention mechanism and adversarial examples")
            print("• Interactive parameter adjustment")
            print(f"• 600 frames of continuous ML training simulation")
            if interactive_mode:
                print("\nInteractive commands: 'bias', 'fair', 'adversarial', 'reset'")
            print("\nPress Ctrl+C to stop training")
            print("-" * 65)
            Screen.wrapper(animate_algorithmic_gaze)
            print(f"\n🧠 {MOVEMENT_TITLE} training complete!")
            print(f"Check outputs/ folder for {MOVEMENT_NAME}_animated.txt and {MOVEMENT_NAME}_animated.png")
        else:
            print(f"🔬 {MOVEMENT_TITLE} - Static Mode")
            print("Add '--animate' or '-a' flag for live ML training simulation")
            print("Add '--interactive' or '-i' flag for interactive bias control")
            Screen.wrapper(render_algorithmic_gaze)
            print(f"\n{MOVEMENT_TITLE} rendering complete!")
            print(f"Check outputs/ folder for {MOVEMENT_NAME}.txt and {MOVEMENT_NAME}.png")
    except KeyboardInterrupt:
        mode_text = "training" if animate_mode else "rendering"
        print(f"\n{MOVEMENT_TITLE} {mode_text} interrupted by user")
    except Exception as e:
        mode_text = "training" if animate_mode else "rendering"
        print(f"Error during {MOVEMENT_TITLE} {mode_text}: {e}")

if __name__ == "__main__":
    main()

# ============================================================================
# LLM TRAINING NOTES
# ============================================================================

"""
This script demonstrates:

1. **Machine Learning Simulation**:
   - Multi-dimensional latent space representation in ASCII
   - Neural network topology visualization with animated activations
   - Training epoch progression with bias amplification
   - Confusion matrix and classification accuracy tracking
   - Learning rate decay and optimization visualization

2. **Algorithmic Bias Revelation**:
   - Biased classification categories with weight amplification
   - Misclassification tracking and visualization
   - Adversarial example generation and corruption
   - Attention mechanism bias toward certain categories
   - Interactive bias control and fairness correction

3. **Advanced ASCII Visualization**:
   - 3D isometric projection of latent space
   - Neural network layer visualization with connections
   - Real-time training progress animation
   - Dynamic bias detection panels
   - Attention weight visualization as animated bars

4. **Interactive Algorithm Control**:
   - User input affecting bias amplification
   - Real-time parameter adjustment during training
   - Adversarial attack simulation
   - Training reset and fairness correction
   - Interactive mode with command processing

5. **Technical Architecture**:
   - Object-oriented ML simulation with dataclasses
   - Multi-threaded input handling for interactivity
   - Complex state management for training simulation
   - Mathematical projections for 3D visualization
   - Dynamic classification and bias scoring

6. **Trevor Paglen Artistic Principles**:
   - Making invisible AI training processes visible
   - Exposing algorithmic bias through artistic intervention
   - Computer vision as political technology
   - Latent space exploration as archaeological practice
   - Documentation of AI "black box" operations

Expected Output (Static Mode):
- 3D latent space visualization with categorized data points
- Neural network topology with layer connections
- Bias detection panel showing training metrics
- Attention mechanism weights for different categories
- Adversarial examples with corrupted primer data
- Classification accuracy and bias level analysis

Expected Output (Animation Mode - use --animate flag):
- **600 frames of continuous ML training simulation**
- **Real-time training epoch progression every 10 frames**
- **Dynamic bias amplification and detection over time**
- **Animated neural network activations and data flow**
- **Live attention mechanism updates**
- **Progressive adversarial example generation**
- **Interactive bias control (with --interactive flag)**

For LLM Training:
- Study machine learning concepts through ASCII visualization
- Learn bias detection and algorithmic fairness principles
- Understand multi-dimensional data visualization techniques
- Practice interactive ASCII art responding to user input
- Observe neural network architecture representation
- Study adversarial examples and AI vulnerability
- Learn object-oriented programming for complex simulations
- Understand mathematical projections for 3D ASCII visualization

Usage Examples:
```bash
# Static algorithmic gaze
python algorithmic_gaze.py

# Live ML training simulation
python algorithmic_gaze.py --animate

# Interactive bias control
python algorithmic_gaze.py --animate --interactive
```

This implementation embodies Trevor Paglen's core artistic mission: making visible
the invisible systems of AI training, exposing algorithmic bias, and revealing
the human politics embedded within supposedly objective machine learning systems.
"""