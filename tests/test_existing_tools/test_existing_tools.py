#!/usr/bin/env python3
"""
MVP Test Suite: Testing AI-Friendliness with Existing Tools
Tests Asciimatics and PyFiglet for natural language command processing
"""

import typer
from asciimatics.screen import Screen
from asciimatics.scene import Scene
from asciimatics.effects import Print, Effect
from asciimatics.renderers import FigletText, Box, ImageFile
from asciimatics.widgets import Frame, Layout, Label
from time import sleep
import sys

app = typer.Typer()


def parse_natural_command(command: str):
    """Simple natural language command parser"""
    command = command.lower()
    
    # Test 1: Banner with border
    if "banner" in command or "text" in command:
        # Extract text between quotes
        import re
        text_match = re.search(r"['\"](.*?)['\"]", command)
        text = text_match.group(1) if text_match else "WibWob"
        
        # Extract font if mentioned
        font = "slant" if "slant" in command else "standard"
        
        # Check if border/box requested
        has_border = "border" in command or "box" in command
        
        return {"type": "banner", "text": text, "font": font, "border": has_border}
    
    # Test 2: Animation
    elif "move" in command and ("star" in command or "element" in command):
        diagonal = "diagonal" in command
        return {"type": "animation", "element": "*", "diagonal": diagonal}
    
    # Test 3: Image conversion
    elif "convert" in command and ("image" in command or ".png" in command):
        # Extract filename
        import re
        file_match = re.search(r"(\S+\.png)", command)
        filename = file_match.group(1) if file_match else "logo.png"
        
        # Extract position
        pos_match = re.search(r"(\d+),\s*(\d+)", command)
        x, y = (int(pos_match.group(1)), int(pos_match.group(2))) if pos_match else (20, 5)
        
        return {"type": "image", "filename": filename, "x": x, "y": y}
    
    return {"type": "unknown", "command": command}


def test1_banner_with_border(screen):
    """Test 1: Create banner with border"""
    # Create FigletText renderer
    figlet = FigletText("WibWob", font="slant")
    
    # Get dimensions of the text
    text_height = figlet.max_height
    text_width = figlet.max_width
    
    # Create box around it
    box = Box(text_width + 4, text_height + 2)
    
    # Display both
    effects = [
        Print(screen, box, x=(screen.width - text_width) // 2 - 2, y=5),
        Print(screen, figlet, x=(screen.width - text_width) // 2, y=6)
    ]
    
    scene = Scene(effects, -1)
    screen.play([scene], stop_on_resize=True)


def test2_animation(screen):
    """Test 2: Animate star moving diagonally"""
    class MovingStar(Effect):
        def __init__(self, screen, **kwargs):
            super(MovingStar, self).__init__(screen, **kwargs)
            self._x = 0
            self._y = 0
            self._stop_frame = 100  # Default stop frame
            
        def reset(self):
            self._x = 0
            self._y = 0
            
        def stop_frame(self):
            return self._stop_frame
            
        def _update(self, frame_no):
            # Clear previous position
            if frame_no > 0 and self._x > 0 and self._y > 0:
                self._screen.print_at(" ", self._x, self._y)
            
            # Update position diagonally
            self._x = frame_no % (self._screen.width - 1)
            self._y = frame_no % (self._screen.height - 1)
            
            # Draw star
            self._screen.print_at("*", self._x, self._y)
            
            # Stop after one diagonal
            if self._x >= self._screen.width - 2 or self._y >= self._screen.height - 2:
                self._stop_frame = frame_no + 1
    
    effects = [MovingStar(screen)]
    scene = Scene(effects, 100)
    screen.play([scene], stop_on_resize=True)


def test3_image_to_ascii(screen):
    """Test 3: Convert image to ASCII and place it"""
    try:
        # Try to load image - 3x larger (height=30 instead of 10)
        image = ImageFile("logo.png", height=30)
        
        # Display at position
        effects = [
            Print(screen, image, x=20, y=5)
        ]
        
        scene = Scene(effects, -1)
        screen.play([scene], stop_on_resize=True)
        
    except Exception as e:
        # If image not found, show placeholder
        screen.print_at("[ Image 'logo.png' not found ]", 20, 5)
        screen.print_at("[ Would display ASCII art here ]", 20, 6)
        screen.print_at(f"Error: {e}", 20, 8)
        screen.refresh()
        sleep(3)


@app.command()
def test(test_number: int = typer.Argument(None, help="Test number (1-3) or leave empty for interactive mode")):
    """Run a specific test or enter interactive mode"""
    
    if test_number:
        if test_number == 1:
            Screen.wrapper(test1_banner_with_border)
        elif test_number == 2:
            Screen.wrapper(test2_animation)
        elif test_number == 3:
            Screen.wrapper(test3_image_to_ascii)
        else:
            typer.echo("Invalid test number. Use 1, 2, or 3.")
    else:
        # Interactive mode
        typer.echo("AI-Friendly ASCII Art Test Suite")
        typer.echo("=" * 40)
        typer.echo("\nExample commands:")
        typer.echo('1. Create a banner saying "WibWob" using slant font and draw a box around it')
        typer.echo('2. Make a star move diagonally across the screen')
        typer.echo('3. Convert logo.png to ASCII art and place it at position 20,5')
        typer.echo("\nType 'quit' to exit")
        
        while True:
            command = typer.prompt("\nEnter command")
            
            if command.lower() == 'quit':
                break
                
            parsed = parse_natural_command(command)
            
            if parsed["type"] == "banner":
                typer.echo(f"Creating banner: '{parsed['text']}' with font '{parsed['font']}'" + 
                          (" and border" if parsed['border'] else ""))
                Screen.wrapper(test1_banner_with_border)
            elif parsed["type"] == "animation":
                typer.echo("Starting animation...")
                Screen.wrapper(test2_animation)
            elif parsed["type"] == "image":
                typer.echo(f"Converting {parsed['filename']} to ASCII at position ({parsed['x']}, {parsed['y']})")
                Screen.wrapper(test3_image_to_ascii)
            else:
                typer.echo("Sorry, I didn't understand that command. Try one of the examples above.")


@app.command()
def demo():
    """Run all three tests in sequence"""
    typer.echo("Running Test 1: Banner with Border...")
    sleep(1)
    Screen.wrapper(test1_banner_with_border)
    
    typer.echo("\nRunning Test 2: Animation...")
    sleep(1)
    Screen.wrapper(test2_animation)
    
    typer.echo("\nRunning Test 3: Image to ASCII...")
    sleep(1)
    Screen.wrapper(test3_image_to_ascii)
    
    typer.echo("\nDemo complete!")


if __name__ == "__main__":
    app()