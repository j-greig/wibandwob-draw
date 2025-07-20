#!/usr/bin/env python3
"""
VHS Recording Automation Script for WibWob Draw
Automates the creation of terminal recordings for all design movement tests
"""

import subprocess
import os
import typer
from pathlib import Path

app = typer.Typer()

def check_vhs_installed():
    """Check if VHS is installed and available"""
    try:
        result = subprocess.run(['vhs', '--version'], capture_output=True, text=True)
        return result.returncode == 0
    except FileNotFoundError:
        return False

def record_tape(tape_path: str, output_dir: str = "outputs"):
    """Record a single VHS tape file"""
    if not os.path.exists(tape_path):
        typer.echo(f"Error: Tape file not found: {tape_path}")
        return False
    
    try:
        typer.echo(f"Recording: {tape_path}")
        result = subprocess.run(['vhs', tape_path], 
                              capture_output=True, text=True, cwd=os.path.dirname(tape_path))
        
        if result.returncode == 0:
            typer.echo(f"✅ Successfully recorded: {tape_path}")
            return True
        else:
            typer.echo(f"❌ Error recording {tape_path}: {result.stderr}")
            return False
    except Exception as e:
        typer.echo(f"❌ Exception while recording {tape_path}: {e}")
        return False

def create_temp_tape_with_format(tape_path: str, output_format: str) -> str:
    """Create a temporary tape file with the specified output format"""
    import tempfile
    import re
    
    # Read original tape file
    with open(tape_path, 'r') as f:
        content = f.read()
    
    # Extract base name for output
    base_name = Path(tape_path).stem
    
    # Replace Output line with new format
    new_output = f'Output "../outputs/{base_name}.{output_format}"'
    content = re.sub(r'Output\s+"[^"]*"', new_output, content)
    
    # Create temporary file
    temp_file = tempfile.NamedTemporaryFile(mode='w', suffix='.tape', delete=False)
    temp_file.write(content)
    temp_file.close()
    
    return temp_file.name

@app.command()
def record_all(format: str = typer.Option("gif", help="Output format: gif, mp4, webm")):
    """Record all VHS tape files in the tapes directory"""
    # Validate format
    valid_formats = ["gif", "mp4", "webm"]
    if format not in valid_formats:
        typer.echo(f"❌ Invalid format: {format}")
        typer.echo(f"Valid formats: {', '.join(valid_formats)}")
        return
    
    if not check_vhs_installed():
        typer.echo("❌ VHS is not installed. Please install VHS first:")
        typer.echo("   Visit: https://github.com/charmbracelet/vhs")
        return
    
    tapes_dir = Path("tapes")
    if not tapes_dir.exists():
        typer.echo("❌ Tapes directory not found. Run from tests/recordings/")
        return
    
    tape_files = list(tapes_dir.glob("*.tape"))
    if not tape_files:
        typer.echo("❌ No .tape files found in tapes/ directory")
        return
    
    typer.echo(f"Found {len(tape_files)} tape files to record:")
    for tape in tape_files:
        typer.echo(f"  - {tape.name}")
    
    typer.echo(f"\\nStarting recordings (format: {format})...")
    
    successful = 0
    failed = 0
    
    for tape_file in tape_files:
        typer.echo(f"Recording: {tape_file.name} → {format}")
        
        # Create temporary tape file with correct output format
        temp_tape_path = create_temp_tape_with_format(str(tape_file), format)
        
        try:
            if record_tape(temp_tape_path):
                typer.echo(f"✅ Successfully recorded: {tape_file.name}")
                successful += 1
            else:
                typer.echo(f"❌ Error recording: {tape_file.name}")
                failed += 1
        finally:
            # Clean up temporary file
            os.unlink(temp_tape_path)
    
    typer.echo(f"\\n📊 Recording Summary:")
    typer.echo(f"   ✅ Successful: {successful}")
    typer.echo(f"   ❌ Failed: {failed}")
    typer.echo(f"   📁 Check outputs/ for generated .{format} files")

@app.command()
def record_single(tape_name: str, format: str = typer.Option("gif", help="Output format: gif, mp4, webm")):
    """Record a single tape file by name"""
    # Validate format
    valid_formats = ["gif", "mp4", "webm"]
    if format not in valid_formats:
        typer.echo(f"❌ Invalid format: {format}")
        typer.echo(f"Valid formats: {', '.join(valid_formats)}")
        return
        
    if not check_vhs_installed():
        typer.echo("❌ VHS is not installed")
        return
    
    tape_path = f"tapes/{tape_name}"
    if not tape_path.endswith('.tape'):
        tape_path += '.tape'
    
    if not os.path.exists(tape_path):
        typer.echo(f"❌ Tape file not found: {tape_path}")
        return
    
    typer.echo(f"Recording: {tape_name} → {format}")
    
    # Create temporary tape file with correct output format
    temp_tape_path = create_temp_tape_with_format(tape_path, format)
    
    try:
        if record_tape(temp_tape_path):
            typer.echo(f"✅ Successfully recorded: {tape_name}")
        else:
            typer.echo(f"❌ Error recording: {tape_name}")
    finally:
        # Clean up temporary file
        os.unlink(temp_tape_path)

@app.command()
def create_individual_tapes():
    """Create individual tape files for each design movement test"""
    
    design_movements = [
        ("test1_calligram", "19th Century Calligram", "Text forming visual shapes"),
        ("test2_swiss_modernist", "Swiss Modernist Grid", "Mathematical precision and clean typography"),
        ("test3_dada_collage", "Dada Collage", "Anti-rational chaos and chance operations"),
        ("test4_bauhaus", "Bauhaus Constructivism", "Form follows function geometric abstraction"),
        ("test5_raygun", "Raygun Magazine", "Deconstructed typography explosion"),
        ("test6_early_web", "Early 2000s Web", "Table layouts and nested frames"),
        ("test7_memphis", "Memphis Design", "Postmodern patterns and anti-functional geometry"),
        ("test8_deconstructivist", "Deconstructivist", "Fragmented architecture and broken grids"),
        ("test9_zine_punk", "Zine/Punk Aesthetic", "DIY rough edges and anti-establishment"),
        ("test10_digital_brutalism", "Digital Brutalism", "Raw computational honesty")
    ]
    
    for test_id, movement_name, description in design_movements:
        test_num = test_id.replace('test', '').replace('_', ' ').strip()
        if test_num.isdigit():
            test_num = int(test_num)
        else:
            test_num = test_id.split('_')[0].replace('test', '')
        
        tape_content = f'''# VHS Tape: {movement_name}
# {description}

Set FontSize 14
Set Width 1200
Set Height 800
Set Theme "One Dark"
Set Padding 20

Output "../outputs/{test_id}.gif"

# Navigate and run test
Type "cd tests/test_advanced"
Enter
Sleep 500ms

Type "python test_design_movements.py test {test_num}"
Enter
Sleep 4s

# Show completion
Type "echo 'Completed: {movement_name}'"
Enter
Sleep 1s

# Preview output files
Type "ls -la outputs/ | tail -2"
Enter
Sleep 2s
'''
        
        tape_path = f"tapes/{test_id}.tape"
        with open(tape_path, 'w') as f:
            f.write(tape_content)
        
        typer.echo(f"✅ Created: {tape_path}")
    
    typer.echo(f"\\n📝 Created {len(design_movements)} individual tape files")

@app.command()
def status():
    """Show VHS installation status and available tapes"""
    typer.echo("🎬 VHS Recording Status")
    typer.echo("=" * 30)
    
    # Check VHS installation
    if check_vhs_installed():
        try:
            result = subprocess.run(['vhs', '--version'], capture_output=True, text=True)
            typer.echo(f"✅ VHS installed: {result.stdout.strip()}")
        except:
            typer.echo("✅ VHS installed (version unknown)")
    else:
        typer.echo("❌ VHS not installed")
        typer.echo("   Install: https://github.com/charmbracelet/vhs")
    
    # Check tape files
    tapes_dir = Path("tapes")
    if tapes_dir.exists():
        tape_files = list(tapes_dir.glob("*.tape"))
        typer.echo(f"\\n📼 Found {len(tape_files)} tape files:")
        for tape in tape_files:
            typer.echo(f"   - {tape.name}")
    else:
        typer.echo("\\n📼 No tapes directory found")
    
    # Check output files
    outputs_dir = Path("outputs")
    if outputs_dir.exists():
        output_files = list(outputs_dir.glob("*"))
        typer.echo(f"\\n🎥 Found {len(output_files)} output files:")
        for output in output_files[:5]:  # Show first 5
            typer.echo(f"   - {output.name}")
        if len(output_files) > 5:
            typer.echo(f"   ... and {len(output_files) - 5} more")
    else:
        typer.echo("\\n🎥 No outputs directory found")

if __name__ == "__main__":
    app()