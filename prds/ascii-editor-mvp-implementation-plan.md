# ASCII Art Editor MVP Implementation Plan

**tl;dr:** Step-by-step implementation plan for Play.core ASCII art editor with dual GUI/API interface, MS-DOS brutalist aesthetic, core drawing tools (pencil, line, rect, fill, text), CP437 charset support, undo/redo, and export capabilities. 15 phases from core engine to full MVP.

## Phase 1: Project Foundation & Play.core Integration
**Goal:** Set up basic project structure with Play.core rendering

### Steps:
1. **Initialize TypeScript project**
   - Create `package.json` with TypeScript, Play.core dependencies
   - Set up `tsconfig.json` with strict mode
   - Create basic folder structure: `src/`, `dist/`, `assets/`
   - **Verify:** Project compiles without errors

2. **Integrate Play.core canvas**
   - Create `src/renderer/PlayCoreRenderer.ts` class
   - Initialize Play.core canvas with monospace font
   - Set up basic canvas sizing (80x25 characters default)
   - **Verify:** Black terminal-style canvas renders

3. **Create canvas state manager**
   - Implement `src/core/CanvasState.ts` as 2D character array
   - Each cell stores: `{ char: string, fgColor: number, bgColor: number }`
   - Default to space character, white fg, black bg
   - **Verify:** Can set/get characters at specific coordinates

## Phase 2: Core Drawing Engine
**Goal:** Basic character placement and rendering pipeline

### Steps:
1. **Implement character rendering**
   - Create `src/renderer/CharacterRenderer.ts`
   - Render CanvasState to Play.core canvas
   - Handle CP437 character mapping
   - **Verify:** Can display individual characters on canvas

2. **Create drawing operations interface**
   - Define `src/core/DrawingOperations.ts` interface
   - Basic operations: `setCharacter()`, `getCharacter()`, `clear()`
   - All operations return success/failure status
   - **Verify:** Can programmatically draw characters

3. **Add cursor system**
   - Implement `src/core/Cursor.ts` with position tracking
   - Visual cursor indicator (blinking block)
   - Cursor bounds checking
   - **Verify:** Cursor moves and stays within canvas bounds

## Phase 3: MS-DOS Brutalist UI Framework
**Goal:** Terminal-style interface with keyboard navigation

### Steps:
1. **Create DOS-style window manager**
   - Implement `src/ui/WindowManager.ts`
   - Single-line title bar with app name
   - Border characters using CP437 box-drawing chars
   - **Verify:** Canvas has proper DOS-style frame

2. **Implement keyboard input handler**
   - Create `src/input/KeyboardHandler.ts`
   - Arrow key navigation, ESC for menus, Enter for actions
   - Key combination support (Ctrl+Z, Ctrl+Y, etc.)
   - **Verify:** Cursor responds to arrow keys

3. **Build menu system**
   - Create `src/ui/MenuSystem.ts`
   - Horizontal menu bar: File, Edit, Tools, View
   - Keyboard shortcuts display (Alt+F for File, etc.)
   - **Verify:** Menus open/close with keyboard navigation

## Phase 4: Tool System Architecture
**Goal:** Modular tool system supporting both GUI and API

### Steps:
1. **Design tool interface**
   - Create `src/tools/Tool.ts` abstract base class
   - Define methods: `onMouseDown()`, `onMouseMove()`, `onMouseUp()`
   - Tool state management and configuration
   - **Verify:** Can create and switch between mock tools

2. **Implement tool manager**
   - Create `src/tools/ToolManager.ts`
   - Active tool tracking and switching
   - Tool parameter management (colors, sizes, etc.)
   - **Verify:** Can register and activate different tools

3. **Create tool palette UI**
   - Implement `src/ui/ToolPalette.ts`
   - ASCII icons for each tool using CP437 chars
   - Keyboard shortcuts for tool switching
   - **Verify:** Visual tool selection with highlighted active tool

## Phase 5: Pencil Tool Implementation
**Goal:** Basic drawing with single characters

### Steps:
1. **Create pencil tool class**
   - Implement `src/tools/PencilTool.ts`
   - Single character drawing on mouse/cursor position
   - Current foreground/background color support
   - **Verify:** Can draw individual characters by clicking

2. **Add mouse input handling**
   - Create `src/input/MouseHandler.ts`
   - Convert mouse coordinates to character grid positions
   - Mouse drag support for continuous drawing
   - **Verify:** Smooth drawing with mouse drag

3. **Implement character selection**
   - Current drawing character display in UI
   - Keyboard shortcuts to cycle through common chars
   - **Verify:** Can change drawing character and see it update

## Phase 6: Line Drawing Tool
**Goal:** Straight line drawing between two points

### Steps:
1. **Implement line algorithm**
   - Create `src/algorithms/LineDrawing.ts`
   - Bresenham's line algorithm for character grid
   - Support for different line characters (─ │ ╱ ╲)
   - **Verify:** Draws accurate straight lines

2. **Create line tool class**
   - Implement `src/tools/LineTool.ts`
   - Click-and-drag interface for line endpoints
   - Preview line while dragging
   - **Verify:** Can draw lines in all directions

3. **Add line character selection**
   - Automatic line character based on direction
   - Manual override for specific line characters
   - **Verify:** Lines use appropriate characters (horizontal, vertical, diagonal)

## Phase 7: Rectangle Tool
**Goal:** Rectangle drawing with outline/fill options

### Steps:
1. **Create rectangle drawing algorithm**
   - Implement `src/algorithms/RectangleDrawing.ts`
   - Outline rectangles using CP437 box characters
   - Fill rectangles with specified character
   - **Verify:** Draws proper rectangle outlines

2. **Build rectangle tool**
   - Implement `src/tools/RectangleTool.ts`
   - Click-and-drag rectangle definition
   - Toggle between outline and filled modes
   - **Verify:** Can draw both outline and filled rectangles

3. **Add corner character handling**
   - Proper corner characters (┌ ┐ └ ┘)
   - Handle overlapping rectangle intersections
   - **Verify:** Rectangles have correct corner characters

## Phase 8: Flood Fill Tool
**Goal:** Fill enclosed areas with characters

### Steps:
1. **Implement flood fill algorithm**
   - Create `src/algorithms/FloodFill.ts`
   - Stack-based flood fill to avoid recursion limits
   - Boundary detection and fill character replacement
   - **Verify:** Correctly fills enclosed areas

2. **Create fill tool class**
   - Implement `src/tools/FillTool.ts`
   - Single-click flood fill activation
   - Fill character and color selection
   - **Verify:** Can fill areas with different characters

3. **Add fill boundaries handling**
   - Respect existing characters as boundaries
   - Handle edge cases (canvas boundaries, infinite fill prevention)
   - **Verify:** Fill respects boundaries and doesn't overflow

## Phase 9: Text Insertion Tool
**Goal:** Multi-character text input and positioning

### Steps:
1. **Create text input system**
   - Implement `src/tools/TextTool.ts`
   - Click to position text cursor
   - Keyboard input for text entry
   - **Verify:** Can type text at clicked positions

2. **Add text rendering**
   - Support for different text orientations
   - Text wrapping at canvas boundaries
   - Backspace and delete functionality
   - **Verify:** Text appears correctly and can be edited

3. **Implement text formatting**
   - Bold/normal character variants where available
   - Text color (foreground/background) support
   - **Verify:** Text formatting applies correctly

## Phase 10: Selection and Copy/Paste
**Goal:** Area selection with copy/paste functionality

### Steps:
1. **Build selection tool**
   - Implement `src/tools/SelectionTool.ts`
   - Rectangular selection with drag interface
   - Visual selection indicators (dashed border)
   - **Verify:** Can select rectangular areas

2. **Create clipboard system**
   - Implement `src/core/Clipboard.ts`
   - Store selected area as character array
   - Copy (Ctrl+C) and paste (Ctrl+V) operations
   - **Verify:** Can copy and paste selections

3. **Add selection manipulation**
   - Move selected area with arrow keys
   - Delete selected content
   - Paste with offset positioning
   - **Verify:** Selection operations work correctly

## Phase 11: Color System
**Goal:** Foreground and background color support

### Steps:
1. **Implement color palette**
   - Create `src/ui/ColorPalette.ts`
   - 16-color DOS palette (black, blue, green, cyan, red, magenta, brown, white, etc.)
   - Separate foreground/background color selection
   - **Verify:** Can select and apply colors

2. **Add color to drawing operations**
   - Update all tools to use current colors
   - Color preview in tool palette
   - Default color settings
   - **Verify:** All drawing tools respect color selection

3. **Create color picker UI**
   - Keyboard shortcuts for common colors
   - Visual color swatches using background characters
   - **Verify:** Color selection interface works

## Phase 12: Undo/Redo System
**Goal:** Action history with undo/redo functionality

### Steps:
1. **Design command pattern**
   - Create `src/core/Command.ts` interface
   - Commands store state changes for undo/redo
   - Each drawing operation as reversible command
   - **Verify:** Can create and execute commands

2. **Implement history manager**
   - Create `src/core/HistoryManager.ts`
   - Command stack with undo/redo operations
   - History size limits and cleanup
   - **Verify:** Undo/redo works for basic operations

3. **Add keyboard shortcuts**
   - Ctrl+Z for undo, Ctrl+Y for redo
   - Visual feedback for undo/redo actions
   - History status in UI
   - **Verify:** Keyboard shortcuts perform undo/redo

## Phase 13: Symbol Palette System
**Goal:** Easy access to CP437 special characters

### Steps:
1. **Create symbol categories**
   - Implement `src/ui/SymbolPalette.ts`
   - Categories: Box Drawing, Block Elements, Arrows, Math, etc.
   - Symbol navigation with keyboard
   - **Verify:** Can browse and select symbols

2. **Build symbol browser**
   - Grid layout for symbol display
   - Keyboard navigation (arrow keys, tab)
   - Symbol insertion with Enter key
   - **Verify:** Symbol browser is usable with keyboard only

3. **Add symbol search/filter**
   - Quick symbol lookup by category
   - Recently used symbols cache
   - **Verify:** Can quickly find needed symbols

## Phase 14: API Interface for LLM Integration
**Goal:** Programmatic access to all GUI operations

### Steps:
1. **Design API interface**
   - Create `src/api/ASCIIEditorAPI.ts`
   - Every GUI action as API method
   - JSON command format for complex operations
   - **Verify:** API methods mirror GUI capabilities

2. **Implement command execution**
   - Batch command execution
   - Command validation and error handling
   - API response format (success/error/state)
   - **Verify:** Can execute drawing operations via API

3. **Add state inspection methods**
   - Get canvas state as JSON
   - Query specific regions or characters
   - Tool and color state access
   - **Verify:** API can read current editor state

## Phase 15: Export and Integration
**Goal:** Save/export functionality and final integration

### Steps:
1. **Implement text export**
   - Raw text file export (.txt)
   - Preserve character positioning and colors
   - Handle different line endings
   - **Verify:** Exported text maintains formatting

2. **Add PNG export**
   - Render canvas to bitmap using Play.core
   - Configurable font and sizing options
   - Maintain monospace character alignment
   - **Verify:** PNG export matches on-screen appearance

3. **Final integration testing**
   - Test all tools working together
   - Verify API/GUI operation parity
   - Performance testing with large canvases
   - **Verify:** All features work cohesively

## MVP Success Criteria
- [ ] Canvas renders ASCII characters correctly
- [ ] All 6 core tools (pencil, line, rectangle, fill, text, selection) work
- [ ] Keyboard-only navigation (brutalist DOS aesthetic)
- [ ] 16-color foreground/background support
- [ ] Undo/redo for all operations
- [ ] Symbol palette with CP437 characters
- [ ] Copy/paste functionality
- [ ] API interface mirrors all GUI operations
- [ ] Export to text and PNG formats
- [ ] Stable performance with 80x25+ canvases

## Deferred for Post-MVP
- Layer system
- Advanced transform operations (rotate, scale)
- File format support (loading existing ASCII art)
- Multi-canvas/document support
- Plugin/extension system
- Advanced selection shapes (lasso, magic wand)

## Technical Stack
- **Core:** TypeScript with strict mode
- **Rendering:** Play.core canvas engine
- **Architecture:** Command pattern for undo/redo
- **Input:** Keyboard-first with mouse support
- **State:** Immutable canvas state management
- **API:** RESTful-style interface for LLM integration