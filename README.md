# Wib&Wob Draw
An LLM-friendly Python CLI Tool for creating ASCII art

## Project Status
Active development with comprehensive test suites demonstrating core capabilities using Asciimatics as the rendering engine.

## Quick Start

### Running Tests
```bash
# Run design movement tests (1-13 available)
cd tests/test_advanced
uv run --with asciimatics,pillow test_design_movements.py test 2  # Swiss Modernist

# Generate high-resolution retina versions
uv run --with pillow generate_retina_outputs.py

# Record terminal demos
cd tests/recordings
./record_all.sh
```

## Features Demonstrated
- **10+ Design Movements**: From 19th Century Calligrams to Digital Brutalism
- **Emoji Support**: Full Unicode rendering with custom fonts
- **Animation**: Frame-based ASCII animations with complex layering
- **Export Formats**: Text, PNG (including 2x/4x retina versions)
- **Natural Language Commands**: LLM-friendly command parsing

## Project Structure
```
wibandwob-draw/
├── README.md                    # Project documentation
├── CLAUDE.md                    # AI assistant guidance
├── HISTORY.md                   # Development log
├── research/                    # Technical architecture research
├── tests/                       # Comprehensive test suites
│   ├── test_advanced/          # Design movement tests
│   │   ├── outputs/            # Generated ASCII art
│   │   └── generate_retina_outputs.py  # High-res rendering
│   ├── test_existing_tools/    # MVP validation tests
│   └── recordings/             # VHS terminal recordings
├── prds/                        # Product requirement documents
└── primers/                     # ASCII art primitive library (symlinked)
```

## Documentation
- **HISTORY.md**: Detailed development log with dated milestones
- **CLAUDE.md**: AI assistant guidance for code development
- **research/**: Library research and architecture decisions
- **prds/**: Strategic planning and analysis documents