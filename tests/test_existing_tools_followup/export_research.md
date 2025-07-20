# Asciimatics Export Research

## Key Findings

### No Built-in Export Methods
- Asciimatics does not provide direct `.save()`, `.export()`, or similar file output methods
- The library is designed for real-time terminal display rather than file output
- No Scene.save() or Screen.capture() methods exist in the core API

### Available Output Capture Methods

#### 1. Screen.get_from(x, y)
- Returns 4-tuple: `(ascii_code, foreground, attributes, background)`
- Must loop through all screen positions to capture full canvas
- Most reliable method for complete screen capture

#### 2. Renderer String Output
- Renderers can return plain text via `print(renderer)` or `str(renderer)`
- Works well for text-based elements like FigletText
- More efficient than screen scraping for simple content

#### 3. TemporaryCanvas Properties
- `TemporaryCanvas.plain_image` - Returns list of strings representing screen content
- `TemporaryCanvas.colour_map` - Returns list of color tuples for each screen cell
- Limited to specific canvas implementations

### Implementation Strategy for WibWob Draw

#### Custom Export Function
```python
def export_canvas_to_file(screen, filename: str):
    """Export current screen content to text file"""
    with open(filename, 'w') as f:
        for y in range(screen.height):
            line = ""
            for x in range(screen.width):
                char_data = screen.get_from(x, y)
                if char_data:
                    char = chr(char_data[0]) if char_data[0] > 0 else ' '
                    line += char
                else:
                    line += ' '
            f.write(line.rstrip() + '\n')
```

#### Format Support Plan
1. **Text (.txt)** - Plain ASCII using `Screen.get_from()` method
2. **ANSI (.ans)** - Include color codes from foreground/background data
3. **HTML (.html)** - Convert to styled HTML with CSS
4. **SVG (.svg)** - Vector format with monospace font rendering
5. **PNG (.png)** - Raster image using PIL/Pillow conversion

### Alternative Approaches

#### External Tools
- **asciinema** - Terminal recording for animations
- **tmux capture-pane** - Session capture functionality
- **script command** - Terminal session recording

#### Custom Wrapper Classes
- Wrapper around Asciimatics that captures renderer output before display
- Maintain internal canvas state alongside screen display
- Enable multiple export formats from same content

### Performance Considerations

#### Screen Scraping Method
- **Pros**: Complete fidelity, captures all visual elements
- **Cons**: O(width × height) complexity, slower for large screens

#### Renderer String Method  
- **Pros**: Fast, direct text output, efficient for simple content
- **Cons**: Limited to basic renderers, no color information

### Recommendations for WibWob Draw

1. **Primary Export**: Use `Screen.get_from()` for complete canvas capture
2. **Fast Export**: Use `str(renderer)` for simple text-only output
3. **Color Support**: Extract color data from screen capture 4-tuples
4. **Multiple Formats**: Build conversion pipeline from captured screen data
5. **Animation Export**: Single-frame capture or external recording tools

This research confirms that while Asciimatics excels at display and animation, export functionality must be custom-built for the WibWob Draw project.