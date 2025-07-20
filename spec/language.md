# Command Language Draft

```
# Emoji and Unicode support
place emoji 🚀 at (10, 5)
draw text "Hello 世界 🌍" at (20, 10)

# Template operations
load template "rounded_border" as border1
place border1 at (0, 0) size (40, 20)

# Layer management  
create layer "background"
create layer "foreground"
set layer "background"
fill rect (0, 0, 80, 24) with "░"

# Unicode box drawing
draw box (10, 5, 30, 15) style "double"
draw line (0, 0) to (20, 20) style "thick"
```

## Exports 

```
# Rich export formats
canvas.export_html()     # With CSS styling and emoji support
canvas.export_svg()      # Vector format preserving Unicode
canvas.export_ansi()     # Terminal colors + Unicode
canvas.export_markdown() # GitHub-flavored with Unicode
```