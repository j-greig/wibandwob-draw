# MVP Test Suite: Testing AI-Friendliness with Existing Tools

## Overview

Based on the research findings, this test suite evaluates AI-friendliness using existing Python libraries before building our own implementation.

### Key Research Insights Applied
- **Asciimatics** provides FigletText support, animation, and image-to-ASCII conversion
- Natural language commands improve LLM code generation accuracy
- Registry pattern and fluent APIs enhance usability

## Test Setup

### Dependencies
- `asciimatics` - Core framework with animation and rendering
- `pyfiglet` - Text rendering (used by Asciimatics)
- `typer` - CLI framework
- `colorama` - Cross-platform color support

### Installation
```bash
pip install -r requirements.txt
```

## 3 Simple Test Tasks

### Test 1: Text Banner with Border =�
**Command**: "Create a banner saying 'WibWob' using slant font and draw a box around it"

**Tests**:
- PyFiglet integration via Asciimatics
- Basic primitive composition (text + border)
- Natural language parsing feasibility

### Test 2: Animation with Moving Element <�
**Command**: "Make a star move diagonally across the screen"

**Tests**:
- Asciimatics Effects/Scene system
- Animation timeline control
- AI understanding of motion concepts

### Test 3: Image-to-ASCII with Placement =�
**Command**: "Convert logo.png to ASCII art and place it at position 20,5"

**Tests**:
- ImageFile renderer
- Coordinate system understanding
- File handling by AI

## Implementation Details

1. Create simple command interpreter with basic string parsing
2. Map natural language to Asciimatics API calls
3. Evaluate AI ability to understand and execute commands

## Success Criteria

- AI completes tasks with minimal clarification
- Natural language maps cleanly to library calls
- Asciimatics provides 80%+ of needed functionality
- Commands feel intuitive for both humans and AI

## Running the Tests

```bash
python3 -m venv ./venv && source venv/bin/activate 
python test_existing_tools.py
```

## Next Steps

After running tests, update HISTORY.md with findings and decide whether to:
1. Build wrapper around Asciimatics
2. Create custom implementation
3. Hybrid approach with Asciimatics core + custom command language