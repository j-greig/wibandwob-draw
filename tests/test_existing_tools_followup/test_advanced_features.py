#!/usr/bin/env python3
"""
Advanced Features Test Suite: Export, Copy/Paste, Pattern Fill, Step Repeat
Testing Asciimatics advanced capabilities for WibWob Draw
"""

import typer
import os
from asciimatics.screen import Screen
from asciimatics.scene import Scene
from asciimatics.effects import Print
from asciimatics.renderers import StaticRenderer, FigletText
from time import sleep
import re

app = typer.Typer()

def load_primitive(name: str) -> list:
    """Load ASCII primitive from file"""
    primitive_path = f"primitives/{name}.txt"
    try:
        with open(primitive_path, 'r') as f:
            return [line.rstrip() for line in f.readlines()]
    except FileNotFoundError:
        return ["[primitive not found]"]

def export_canvas_to_file(screen, filename: str):
    """Export current screen content to text file"""
    output_path = f"outputs/{filename}"
    with open(output_path, 'w') as f:
        for y in range(screen.height):
            line = ""
            for x in range(screen.width):
                char_data = screen.get_from(x, y)
                if char_data:
                    # char_data is (ascii_code, foreground, attributes, background)
                    char = chr(char_data[0]) if char_data[0] > 0 else ' '
                    line += char
                else:
                    line += ' '
            f.write(line.rstrip() + '\n')
    print(f"Canvas exported to {output_path}")

def place_primitive_at(screen, primitive_lines: list, x: int, y: int):
    """Place primitive at specific position on screen"""
    for i, line in enumerate(primitive_lines):
        if y + i < screen.height:
            for j, char in enumerate(line):
                if x + j < screen.width and char != ' ':
                    screen.print_at(char, x + j, y + i)

def test4_export_capabilities(screen):
    """Test 4: Export final artwork to file"""
    # Create some content
    figlet = FigletText("EXPORT", font="slant")
    woman = load_primitive("woman")
    
    # Clear screen
    screen.clear()
    
    # Place content
    screen.print_at("Testing export capabilities:", 2, 2)
    effects = [Print(screen, figlet, x=10, y=5)]
    
    # Manually render figlet to screen
    figlet_lines = str(figlet).split('\n')
    for i, line in enumerate(figlet_lines):
        screen.print_at(line, 10, 5 + i)
    
    # Place woman primitive
    place_primitive_at(screen, woman, 50, 10)
    
    screen.refresh()
    sleep(2)
    
    # Export to file
    export_canvas_to_file(screen, "test4_export_result.txt")
    
    screen.print_at("Exported to outputs/test4_export_result.txt", 2, screen.height - 2)
    screen.refresh()
    sleep(2)

def test5_copy_paste_primitive(screen):
    """Test 5: Copy/paste woman primitive at multiple positions"""
    woman = load_primitive("woman")
    
    screen.clear()
    screen.print_at("Test 5: Copy/Paste Primitive", 2, 2)
    
    # Place woman at different positions
    positions = [(10, 5), (25, 8), (40, 12), (15, 15)]
    
    for pos in positions:
        place_primitive_at(screen, woman, pos[0], pos[1])
        screen.refresh()
        sleep(0.5)
    
    screen.print_at("Woman primitive placed at 4 positions", 2, screen.height - 2)
    screen.refresh()
    sleep(2)
    
    # Export result
    export_canvas_to_file(screen, "test5_copy_paste_result.txt")

def test6_pattern_fill(screen):
    """Test 6: Fill area with woman primitive pattern"""
    woman = load_primitive("woman")
    woman_height = len(woman)
    woman_width = max(len(line) for line in woman) if woman else 1
    
    screen.clear()
    screen.print_at("Test 6: Pattern Fill", 2, 2)
    
    # Define fill area
    fill_x, fill_y = 5, 5
    fill_width, fill_height = 60, 15
    
    # Draw border around fill area
    for x in range(fill_x, fill_x + fill_width):
        screen.print_at("-", x, fill_y - 1)
        screen.print_at("-", x, fill_y + fill_height)
    for y in range(fill_y, fill_y + fill_height):
        screen.print_at("|", fill_x - 1, y)
        screen.print_at("|", fill_x + fill_width, y)
    
    # Fill with woman pattern
    y_pos = fill_y
    while y_pos < fill_y + fill_height:
        x_pos = fill_x
        while x_pos < fill_x + fill_width:
            # Place woman if it fits
            if y_pos + woman_height <= fill_y + fill_height:
                place_primitive_at(screen, woman, x_pos, y_pos)
            x_pos += woman_width + 2  # spacing between instances
        y_pos += woman_height + 1  # spacing between rows
        screen.refresh()
        sleep(0.3)
    
    screen.print_at("Pattern fill complete", 2, screen.height - 2)
    screen.refresh()
    sleep(2)
    
    # Export result
    export_canvas_to_file(screen, "test6_pattern_fill_result.txt")

def test7_step_repeat_diagonal(screen):
    """Test 7: Step repeat woman diagonally 5x from pos 5,5 to pos 70,40"""
    woman = load_primitive("woman")
    
    screen.clear()
    screen.print_at("Test 7: Step Repeat Diagonal", 2, 2)
    screen.print_at("Command: 'step repeat @primitive/woman diagonally 5x from pos 5,5 to pos 70,40'", 2, 3)
    
    # Calculate 5 positions along diagonal
    start_x, start_y = 5, 5
    end_x, end_y = 70, 40
    
    positions = []
    for i in range(5):
        t = i / 4.0 if i < 4 else 1.0  # Interpolation factor
        x = int(start_x + (end_x - start_x) * t)
        y = int(start_y + (end_y - start_y) * t)
        positions.append((x, y))
    
    # Place woman at each position
    for i, (x, y) in enumerate(positions):
        place_primitive_at(screen, woman, x, y)
        screen.print_at(f"Placed {i+1}/5 at ({x}, {y})", 2, screen.height - 3)
        screen.refresh()
        sleep(0.8)
    
    screen.print_at("Step repeat complete", 2, screen.height - 2)
    screen.refresh()
    sleep(2)
    
    # Export result
    export_canvas_to_file(screen, "test7_step_repeat_result.txt")

def parse_step_repeat_command(command: str):
    """Parse natural language step repeat command"""
    # Example: "step repeat @primitive/woman diagonally 5x from pos 5,5 to pos 70,40"
    command = command.lower()
    
    # Extract primitive name
    primitive_match = re.search(r"@primitive/(\w+)", command)
    primitive = primitive_match.group(1) if primitive_match else "woman"
    
    # Extract count
    count_match = re.search(r"(\d+)x", command)
    count = int(count_match.group(1)) if count_match else 5
    
    # Extract positions
    pos_matches = re.findall(r"pos\s+(\d+),\s*(\d+)", command)
    if len(pos_matches) >= 2:
        start_pos = (int(pos_matches[0][0]), int(pos_matches[0][1]))
        end_pos = (int(pos_matches[1][0]), int(pos_matches[1][1]))
    else:
        start_pos = (5, 5)
        end_pos = (70, 40)
    
    diagonal = "diagonal" in command
    
    return {
        "type": "step_repeat",
        "primitive": primitive,
        "count": count,
        "start_pos": start_pos,
        "end_pos": end_pos,
        "diagonal": diagonal
    }

@app.command()
def test(test_number: int = typer.Argument(None, help="Test number (4-7) or leave empty for interactive mode")):
    """Run a specific advanced test"""
    
    if test_number:
        if test_number == 4:
            Screen.wrapper(test4_export_capabilities)
        elif test_number == 5:
            Screen.wrapper(test5_copy_paste_primitive)
        elif test_number == 6:
            Screen.wrapper(test6_pattern_fill)
        elif test_number == 7:
            Screen.wrapper(test7_step_repeat_diagonal)
        else:
            typer.echo("Invalid test number. Use 4, 5, 6, or 7.")
    else:
        # Interactive mode
        typer.echo("Advanced Features Test Suite")
        typer.echo("=" * 40)
        typer.echo("\nAvailable tests:")
        typer.echo("4. Export canvas to file")
        typer.echo("5. Copy/paste primitive at multiple positions")
        typer.echo("6. Pattern fill area with primitive")
        typer.echo("7. Step repeat primitive diagonally")
        typer.echo("\nExample step repeat command:")
        typer.echo("'step repeat @primitive/woman diagonally 5x from pos 5,5 to pos 70,40'")
        typer.echo("\nType 'quit' to exit")
        
        while True:
            command = typer.prompt("\nEnter command or test number")
            
            if command.lower() == 'quit':
                break
                
            # Check if it's a test number
            if command.isdigit():
                test_num = int(command)
                if 4 <= test_num <= 7:
                    [test4_export_capabilities, test5_copy_paste_primitive, 
                     test6_pattern_fill, test7_step_repeat_diagonal][test_num - 4]
                    Screen.wrapper([test4_export_capabilities, test5_copy_paste_primitive, 
                                   test6_pattern_fill, test7_step_repeat_diagonal][test_num - 4])
                else:
                    typer.echo("Invalid test number. Use 4, 5, 6, or 7.")
            elif "step repeat" in command.lower():
                # Parse and execute step repeat command
                parsed = parse_step_repeat_command(command)
                typer.echo(f"Executing step repeat: {parsed['count']}x {parsed['primitive']} from {parsed['start_pos']} to {parsed['end_pos']}")
                Screen.wrapper(test7_step_repeat_diagonal)
            else:
                typer.echo("Enter a test number (4-7) or a step repeat command.")

@app.command()
def demo():
    """Run all advanced tests in sequence"""
    typer.echo("Running Advanced Features Demo...")
    
    tests = [
        ("Test 4: Export Capabilities", test4_export_capabilities),
        ("Test 5: Copy/Paste Primitive", test5_copy_paste_primitive),
        ("Test 6: Pattern Fill", test6_pattern_fill),
        ("Test 7: Step Repeat Diagonal", test7_step_repeat_diagonal)
    ]
    
    for name, test_func in tests:
        typer.echo(f"\n{name}...")
        sleep(1)
        Screen.wrapper(test_func)
    
    typer.echo("\nAdvanced demo complete! Check outputs/ folder for exported files.")

if __name__ == "__main__":
    app()