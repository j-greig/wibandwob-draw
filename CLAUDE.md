# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**WibWob Draw** is an LLM-friendly Python CLI tool for creating ASCII art. The project has progressed from research to active development with comprehensive test suites demonstrating core capabilities using Asciimatics as the rendering engine.

## Memories
- The project/tool name is 'Wib&Wob Draw'
- Take care to update @HISTORY.md with dated key milestones (using system date to verify day) containing thoughts/realisations/links/snippets/quotes as the project evolves.
- All planning processes that result in a plan longer than around 10 lines or are reasonably complex enough not to be held in human users short term memory should be saved in a suitable named and located markdown file, defaulting to location ./prds, and be well structured with a terse keyword-rich summary at the top less than 280 chars total.

## Development Commands

**Current Test Commands** (use `uv` for Python dependency management):
- `cd tests/test_advanced && uv run --with asciimatics,pillow test_design_movements.py test N` - Run specific design movement test (N=1-13)
- `cd tests/test_advanced && uv run --with pillow generate_retina_outputs.py` - Generate high-res retina versions
- `cd tests/recordings && ./record_all.sh` - Record VHS terminal demos

**Future Implementation** (when core library is built):
- `python -m wibwobdraw --help` - CLI help
- `pip install -e .` - Development install

## Architecture and Design Decisions

### Core System Design
- **Canvas Storage**: Dictionary-based sparse storage for small canvases (<1000 cells), CSR matrices for large ones
- **Command Pattern**: All operations use command pattern for undo/redo capability
- **Parsing**: Lark parser with LALR(1) grammar for natural language-style commands
- **Performance**: Progressive optimization strategy based on canvas size

### Key Libraries (Research Complete)
1. **PyFiglet**: ASCII font rendering (immediate integration priority)
2. **Asciimatics**: Advanced rendering framework and animation capabilities
3. **ASCII Magic**: Image-to-ASCII conversion with AI integration potential
4. **Lark**: Command language parsing
5. **Typer**: CLI framework for implementation

### Planned MVP API Structure
```python
canvas = Canvas(80, 24)
canvas.line(0, 0, 10, 10, char='*')
canvas.rect(20, 5, 30, 10, char='#', filled=False)
canvas.text(40, 12, "Hello World")
print(canvas.render())
canvas.save("art.json")
```

## Command Language Specification

The project includes a draft command language specification at `spec/language.md` supporting:
- Natural language-style commands for LLM compatibility
- Emoji and Unicode character support
- Vector-like operations (place, repeat, fill, transform)
- Export to multiple formats (text, ANSI, HTML, SVG, PNG)

## Development Rules and Workflow

### HISTORY.md Maintenance (Mandatory)
All development work must be documented in `HISTORY.md` using this exact format:
```
## Month DD YYYY
- List item with keyword summary and any file @dir/subdir/etc/filename.ext or www.website.com/links
```

**Subitem Format**: For detailed explanations or quotes, use indented subitems:
```
- Main task description @filename.ext
  - "Quote or detailed explanation"
  - Additional context or notes
```

**RULE**: Humans and AIs must summarize each key task in terse format with proper file references and links.

### Project Files Structure
- `research/` - Contains comprehensive library research and technical architecture decisions
- `spec/` - Command language and API specifications
- **Implementation pending**: Core modules will be in `wibwobdraw/` package

### Key Research Documents
- `research/claude_ascii_art_libray_research.md` - Technical architecture guide with performance strategies
- `research/chatgpt-research-thoughts.md` - Top 5 strategic library recommendations
- `research/claude_take_on_chatgpt_research.md` - Analysis of missing architectural elements

## Implementation Priority

When beginning implementation, follow this order:
1. **Core Canvas System** (`wibwobdraw/canvas.py`) - Sparse storage with dictionary backend
2. **Basic Primitives** (`wibwobdraw/primitives.py`) - Line, rectangle, text operations
3. **Command Pattern** (`wibwobdraw/commands.py`) - Undo/redo capability
4. **CLI Interface** (`wibwobdraw/cli.py`) - Typer-based command interface
5. **PyFiglet Integration** - ASCII font rendering
6. **Asciimatics Integration** - Advanced rendering patterns

## Art File Handling

**CRITICAL**: Never delete files in the project without explicit permission. This includes any art files, research documents, or specification files that may be created during development.