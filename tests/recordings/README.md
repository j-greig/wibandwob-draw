# WibWob Draw Recording Suite

Automated terminal recording system for creating demo videos and GIFs of WibWob Draw design movement tests using [VHS](https://github.com/charmbracelet/vhs).

## Setup

### 1. Install VHS
```bash
# macOS
brew install vhs

# Or download from releases
# https://github.com/charmbracelet/vhs/releases
```

### 2. Install Dependencies
VHS requires `ttyd` and `ffmpeg`:
```bash
# macOS
brew install ttyd ffmpeg

# Ubuntu/Debian
sudo apt install ttyd ffmpeg
```

## Usage

### Quick Start
```bash
cd tests/recordings
./status.sh                    # Check VHS installation and tape files
./record_all.sh                # Record all demos as GIF (default)
./record_all.sh mp4            # Record all demos as MP4 videos
./record_all.sh webm           # Record all demos as WebM videos

# OR using Python (requires typer)
python record_demos.py status               # Check installation  
python record_demos.py record-all           # Record all demos (GIF default)
python record_demos.py record-all --format mp4  # Record as MP4
```

### Individual Commands

#### Check Status
```bash
./status.sh                          # Shell script (no dependencies)
python record_demos.py status        # Python version (requires typer)
```
Shows VHS installation status and available tape files.

#### Record All Demos
```bash
./record_all.sh [format]             # Shell script (recommended)
./record_all.sh gif                  # Record as GIF (default)
./record_all.sh mp4                  # Record as MP4 videos
./record_all.sh webm                 # Record as WebM videos

python record_demos.py record-all --format [format]  # Python version
```
Records all tape files and generates outputs in specified format.

#### Record Single Demo
```bash
vhs tapes/test1_calligram.tape                        # Direct VHS (GIF)
python record_demos.py record-single test1_calligram  # Python (GIF default)
python record_demos.py record-single test1_calligram --format mp4  # Python (MP4)
```
Records a specific tape file in specified format.

## File Structure

```
tests/recordings/
├── README.md                    # This file
├── record_demos.py             # Python automation script (requires typer)
├── record_all.sh               # Shell script (no dependencies)
├── status.sh                   # Status check script
├── tapes/                      # VHS tape scripts (12 files)
│   ├── test1_calligram.tape
│   ├── test2_swiss_modernist.tape
│   ├── test3_dada_collage.tape
│   ├── test4_bauhaus.tape
│   ├── test5_raygun.tape
│   ├── test6_early_web.tape
│   ├── test7_memphis.tape
│   ├── test8_deconstructivist.tape
│   ├── test9_zine_punk.tape
│   ├── test10_digital_brutalism.tape
│   └── design_movements_demo.tape
└── outputs/                    # Generated recordings
    ├── test1_calligram.gif
    ├── test2_swiss_modernist.gif
    └── ... (up to 12 GIF files)
```

## Tape Script Format

VHS tape scripts (`.tape` files) define the recording process:

```tape
# Configuration
Set FontSize 14
Set Width 1200  
Set Height 800
Set Theme "One Dark"
Set Padding 20

# Output file
Output "../outputs/demo.gif"

# Commands to execute
Type "cd tests/test_advanced"
Enter
Sleep 500ms

Type "python test_design_movements.py test 1"
Enter
Sleep 4s
```

## Design Movement Tests

The recording suite covers all 10 design movement tests:

1. **19th Century Calligram** - Text forming visual shapes
2. **Swiss Modernist Grid** - Mathematical precision and clean typography  
3. **Dada Collage** - Anti-rational chaos and chance operations
4. **Bauhaus Constructivism** - Form follows function geometric abstraction
5. **Raygun Magazine** - Deconstructed typography explosion
6. **Early 2000s Web** - Table layouts and nested frames
7. **Memphis Design** - Postmodern patterns and anti-functional geometry
8. **Deconstructivist** - Fragmented architecture and broken grids
9. **Zine/Punk Aesthetic** - DIY rough edges and anti-establishment
10. **Digital Brutalism** - Raw computational honesty

## Output Formats

The recording scripts support multiple output formats through command-line options:

### Supported Formats
- **GIF** (default) - For web sharing and documentation, smaller file sizes
- **MP4** - For video platforms and presentations, excellent compression
- **WebM** - For web optimization, smaller than MP4 for web use

### Format Comparison
| Format | Best For | File Size | Quality | Browser Support |
|--------|----------|-----------|---------|-----------------|
| GIF | Documentation, web embedding | Medium | Good | Universal |
| MP4 | Video platforms, presentations | Small | Excellent | Universal |
| WebM | Web optimization, streaming | Smallest | Excellent | Modern browsers |

### Using Different Formats
The scripts automatically modify tape files at runtime to use the specified format:

```bash
# Shell script usage
./record_all.sh gif          # Creates *.gif files
./record_all.sh mp4          # Creates *.mp4 files  
./record_all.sh webm         # Creates *.webm files

# Python script usage
python record_demos.py record-all --format gif
python record_demos.py record-all --format mp4
python record_demos.py record-all --format webm
```

Original tape files remain unchanged - the scripts create temporary versions with modified `Output` directives.

## Customization

### Terminal Appearance
Modify tape files to customize terminal appearance:
```tape
Set FontSize 16              # Font size
Set Width 1400              # Terminal width
Set Height 1000             # Terminal height  
Set Theme "Dracula"         # Color theme
Set Padding 25              # Padding around terminal
Set Margin 15               # Margin around recording
```

### Timing Control
Adjust timing for better recordings:
```tape
Sleep 500ms                 # Short pause
Sleep 2s                    # Longer pause
Type@500ms "slow typing"    # Typing speed
```

### Available Themes
- One Dark, Dracula, Monokai
- Terminal.app themes
- Custom themes via CSS

## Troubleshooting

### VHS Not Found
```bash
# Check installation
which vhs
vhs --version

# Reinstall if needed
brew reinstall vhs
```

### ttyd/ffmpeg Missing
```bash
# macOS
brew install ttyd ffmpeg

# Ubuntu
sudo apt update && sudo apt install ttyd ffmpeg
```

### Permission Issues
```bash
# Make script executable
chmod +x record_demos.py

# Run with python explicitly
python record_demos.py status
```

### Recording Quality
- Increase `FontSize` for better readability
- Use `Width 1400` and `Height 1000` for high resolution
- Choose themes with good contrast (One Dark, Dracula)

## Integration

### Automated CI/CD
Add to GitHub Actions:
```yaml
- name: Record Demos
  run: |
    cd tests/recordings
    python record_demos.py create-individual-tapes
    python record_demos.py record-all
```

### Portfolio Generation
Generated GIFs can be used for:
- Project documentation
- Portfolio showcases  
- Educational materials
- Social media content

## Performance

- Individual test recordings: ~10-15 seconds each
- Complete demo recording: ~2-3 minutes
- File sizes: 500KB - 2MB per GIF depending on complexity
- Processing time: ~30 seconds per recording on modern hardware

---

**Note**: This recording system captures the actual ASCII art generation process, providing dynamic visual documentation of WibWob Draw's capabilities across 150+ years of graphic design history.