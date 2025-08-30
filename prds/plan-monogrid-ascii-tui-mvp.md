# Product Requirements Document: MonoGrid ASCII TUI Editor MVP

**tl;dr:** Generative ASCII art editor inspired by Kim Asendorf's monogrid, built with MS-DOS TUI brutalist aesthetics using Play.core. Combines procedural grid generation with manual editing capabilities, featuring CP437 characters, 16-color palette, and both human GUI and AI API interfaces.

## 1. Project Vision

Create a web-based ASCII art editor that merges **generative art principles** from monogrid with **manual editing capabilities** in a **MS-DOS terminal interface**. The tool generates initial compositions algorithmically, then allows fine-tuning through traditional drawing tools, creating a hybrid creative workflow.

### Core Aesthetic Pillars
- **Monogrid DNA**: Rectangular grids, algorithmic composition, simultaneous pattern generation
- **TUI Brutalism**: Monochrome palette, box-drawing characters, keyboard-first navigation
- **CP437 Heritage**: Full IBM extended ASCII character set, DOS color palette
- **Dual Interface**: Human editing GUI + AI command API on shared canvas

## 2. Generative System Design

### 2.1 Grid Foundation Algorithm
**Purpose**: Create initial rectangular partition structure using ASCII box-drawing characters

**Implementation**:
- Start with empty 80x25 (or configurable) character grid
- Recursive subdivision algorithm creates nested rectangles
- Use CP437 box-drawing chars: `┌─┐│└┘├┤┬┴┼`
- Each subdivision creates 2-8 child rectangles with random dimensions
- Minimum rectangle size: 3x2 characters (allows content + border)

```
Initial Grid Subdivision Example:
┌─────────────┬──────────────────┬─────────────┐
│             │                  │             │
│    Zone A   │     Zone B       │   Zone C    │
│             │                  │             │
├─────────────┼──────┬───────────┼─────────────┤
│             │      │           │             │
│   Zone D    │ ZoneE│  Zone F   │   Zone G    │
│             │      │           │             │
└─────────────┴──────┴───────────┴─────────────┘
```

### 2.2 Content Generation Algorithms
**Purpose**: Fill each grid rectangle with procedural ASCII patterns

**Algorithm Types** (Run simultaneously, inspired by monogrid's 16 parallel algorithms):

1. **Character Field Generators (4 types)**:
   - `SOLID`: Fill with single character (░▒▓█)
   - `NOISE`: Random character scatter from subset
   - `PATTERN`: Repeating motifs (∴∵◦•∙⋅)
   - `GRADIENT`: Density gradients using shading chars

2. **Line Pattern Generators (4 types)**:
   - `HORIZONTAL`: ═══ patterns
   - `VERTICAL`: ║║║ patterns  
   - `DIAGONAL`: ╱╲╳ patterns
   - `CROSSHATCH`: ┼├┤┬┴ intersections

3. **Organic Generators (4 types)**:
   - `CELLULAR`: Conway's Game of Life iterations
   - `PERLIN`: Noise-based organic shapes
   - `FLOW`: Directional flow patterns ↑↓←→
   - `SPIRAL`: Radial patterns ◐◑◒◓

4. **Reset/Modifier Algorithms (4 types)**:
   - `CLEAR`: Return zones to empty/minimal state
   - `INVERT`: Swap foreground/background
   - `ROTATE`: Character rotation within zones
   - `MIRROR`: Horizontal/vertical mirroring

### 2.3 Color System Integration
- **Foreground**: Character color from DOS 16-color palette
- **Background**: Cell background from DOS 16-color palette  
- **Palette Zones**: Each rectangle can have constrained color palette (2-4 colors)
- **Global Harmony**: Master palette ensures visual coherence

## 3. MS-DOS TUI Interface Design

### 3.1 Screen Layout (Brutalist Aesthetic)
```
┌─ MONOGRID ASCII EDITOR v1.0 ──────────────────────────────────────────────┐
│ [F]ile [E]dit [T]ools [G]enerate [V]iew                            80x25  │
├────────────────────────────────────────────────────────────────────────────┤
│╔═══════════════════════════════════════════════════════════════════════╗ │ │
│║                                                                       ║ │ │
│║                         CANVAS AREA                                   ║ │T│
│║                                                                       ║ │O│
│║                                                                       ║ │O│
│║                                                                       ║ │L│
│║                                                                       ║ │S│
│║                                                                       ║ │ │
│╚═══════════════════════════════════════════════════════════════════════╝ │ │
├────────────────────────────────────────────────────────────────────────────┤
│ MODE: PENCIL │ CHAR: █ │ FG: ░░ │ BG: ██ │ [G]en │ [U]ndo │ [SPACE] Tool │
└────────────────────────────────────────────────────────────────────────────┘
```

### 3.2 Keyboard-First Navigation
- **F1-F4**: Menu access (File, Edit, Tools, Generate)
- **SPACE**: Tool palette popup
- **G**: Generate new grid
- **U**: Undo, **R**: Redo
- **C**: Color palette popup
- **1-9**: Quick character presets
- **Arrow Keys**: Cursor movement
- **Enter**: Apply current tool
- **ESC**: Cancel operation/close popup

### 3.3 Tool Palette (Vertical Panel)
```
┌─┐
│█│ Pencil  [1]
│─│ Line    [2]  
│▢│ Rect    [3]
│▣│ Fill    [4]
│T│ Text    [5]
│□│ Select  [6]
│G│ Generate[7]
│◐│ Pattern [8]
└─┘
```

## 4. Technical Implementation Plan

### Phase 1: Generative Grid System (Weeks 1-2)
**Goal**: Core grid generation and pattern algorithms

#### Steps:
- [ ] **Grid Subdivision Algorithm**
  - Implement recursive rectangle partitioning
  - Box-drawing character placement system
  - Minimum/maximum rectangle size constraints
  - Grid validation and repair functions

- [ ] **Pattern Generation Engine**
  - Base algorithm interface: `PatternGenerator`
  - Implement 16 pattern algorithms (4 per category)
  - Pattern parameterization (density, direction, seed)
  - Simultaneous multi-pattern execution

- [ ] **Integration with CanvasState**
  - Extend existing `CanvasState.ts` for generative workflows
  - Pattern application to rectangular regions
  - Grid metadata storage (zones, algorithms, parameters)
  - State serialization for pattern reproduction

**Verification**: Can generate complex ASCII grid compositions automatically

### Phase 2: TUI Interface Enhancement (Weeks 2-3)
**Goal**: MS-DOS brutalist interface with keyboard navigation

#### Steps:
- [ ] **Menu System Redesign**
  - Horizontal menu bar with F-key activation
  - Popup menus with ASCII box drawing
  - Keyboard-only navigation throughout
  - Status bar with current mode/tool display

- [ ] **Tool Palette Integration**
  - Vertical tool panel with ASCII icons
  - Tool switching with number keys
  - Current tool highlighting
  - Tool parameter display

- [ ] **Color System Enhancement**
  - DOS 16-color palette popup (4x4 grid)
  - Separate foreground/background selection
  - Color preview in status bar
  - Quick color shortcuts

**Verification**: Complete keyboard-only workflow, no mouse dependency

### Phase 3: Generator Tool Integration (Weeks 3-4)
**Goal**: Seamless integration between generative and manual tools

#### Steps:
- [ ] **Generator Tool Class**
  - New tool: `GeneratorTool.ts`
  - Click region to trigger pattern generation
  - Pattern selection popup menu
  - Real-time parameter adjustment

- [ ] **Manual Override System**
  - Edit generated content with existing tools
  - Pattern mask system (protect/expose areas)
  - Regenerate with manual constraints
  - Undo/redo integration with generation steps

- [ ] **Hybrid Workflow UI**
  - Generate button in tool palette
  - Pattern library browser
  - Generation history tracking
  - Export generation parameters

**Verification**: Fluid workflow between automatic generation and manual editing

### Phase 4: Advanced Pattern Features (Weeks 4-5)
**Goal**: Sophisticated pattern generation matching monogrid complexity

#### Steps:
- [ ] **Multi-Algorithm Composition**
  - Layer multiple patterns per region
  - Pattern blending modes (replace, add, multiply)
  - Cross-pattern interference simulation
  - Algorithm weight and influence controls

- [ ] **Animation Preview System**
  - Step-by-step pattern evolution display
  - Timeline scrubbing for pattern development
  - Export animation frames as text sequences
  - Real-time parameter adjustment preview

- [ ] **Pattern Library System**
  - Save/load custom pattern presets
  - Pattern categorization and tagging
  - Community pattern sharing format
  - Random pattern discovery mode

**Verification**: Complex, evolving patterns that maintain visual coherence

### Phase 5: AI API Enhancement (Week 5)
**Goal**: Comprehensive API for AI agent interaction

#### Steps:
- [ ] **Generative API Commands**
  - `generateGrid(config)`: Create new grid structure
  - `applyPattern(region, algorithm, params)`: Apply pattern to area
  - `evolvePattern(steps)`: Run pattern evolution
  - `queryComposition()`: Analyze current grid structure

- [ ] **Pattern Analysis Methods**
  - `getPatternInfo(region)`: Identify current patterns
  - `suggestPatterns(context)`: AI pattern recommendations
  - `validateComposition()`: Check visual harmony
  - `exportGenerationScript()`: Reproduce current state

- [ ] **Batch Operation Support**
  - Execute multiple generation commands atomically
  - Pattern sequencing and timing
  - Conditional pattern application
  - Error handling and state rollback

**Verification**: AI agents can create complex compositions programmatically

### Phase 6: Export and Polish (Week 6)
**Goal**: Professional output capabilities and final polish

#### Steps:
- [ ] **Enhanced Export Options**
  - Export with generation metadata
  - Animation sequence export (GIF-like text frames)
  - Interactive HTML export with pattern replay
  - High-res PNG with custom font rendering

- [ ] **Performance Optimization**
  - Pattern generation caching
  - Large canvas performance (160x50+)
  - Memory usage optimization
  - Real-time pattern preview efficiency

- [ ] **Documentation and Examples**
  - Pattern algorithm documentation
  - API usage examples
  - Preset composition library
  - User workflow tutorials

**Verification**: Production-ready tool with comprehensive output options

## 5. Monogrid Art References Integration

### 5.1 Visual Elements from Provided Artworks

From the 3D cube grid structure:
```
   a───────────b────────────c
  /│          /│           /│
 / │ /ᐠ｡ꞈ｡ᐟ\ / │  /ᐠ｡ꞈ｡ᐟ\ / │
d───────────e────────────f  │
```
- **3D Grid Simulation**: Use perspective ASCII chars `\/│─` for depth illusion
- **Pattern Repetition**: Systematic character motif distribution across grid
- **Structural Clarity**: Clear geometric boundaries with content distinction

From the bordered composition:
```
┌██████████████████████████████████████████████████████████████████████████┐
│██████████████████████████████████████████████████████████████████████████│
│░░╔███████████████████████████████████████████████████████████████████╗░░░│
```
- **Layered Borders**: Multiple border styles (solid, shaded, box-drawing)
- **Hierarchical Structure**: Border-within-border composition
- **Density Variation**: Different character densities for visual weight
- **Emoji Integration**: Selective use of Unicode symbols as focal points

### 5.2 Algorithmic Patterns Inspired by Monogrid

1. **Grid Emergence**: Start with random noise, evolve toward structured grids
2. **Parallel Processing**: Multiple algorithms affecting same canvas simultaneously  
3. **Organic vs Geometric**: Balance between structured grids and organic patterns
4. **Temporal Evolution**: Patterns that change over time/iteration
5. **Scale Harmony**: Consistent proportions across different pattern types

## 6. Success Criteria for MVP

### Core Functionality
- [ ] Generate complex ASCII grid compositions automatically
- [ ] Manual editing tools work seamlessly with generated content
- [ ] Full keyboard navigation with MS-DOS aesthetic
- [ ] 16-color DOS palette with foreground/background support
- [ ] Undo/redo for both manual and generative operations
- [ ] Export to text, ANSI, and PNG formats

### Generative Features
- [ ] 16 distinct pattern algorithms running simultaneously
- [ ] Recursive grid subdivision with proper box-drawing characters
- [ ] Pattern evolution and animation preview
- [ ] Hybrid manual/automatic workflow
- [ ] Pattern library and preset system

### Technical Requirements
- [ ] Stable performance with 80x25+ canvases
- [ ] API interface for AI agent integration
- [ ] Generation parameter export/import
- [ ] Memory efficient pattern caching
- [ ] Cross-browser compatibility

### User Experience
- [ ] Zero mouse dependency (full keyboard control)
- [ ] Intuitive pattern generation workflow
- [ ] Clear visual hierarchy in interface
- [ ] Responsive pattern parameter adjustment
- [ ] Context-sensitive help system

## 7. Technical Architecture

### 7.1 Extended Core Classes

```typescript
// Pattern generation system
interface PatternGenerator {
  generate(region: Rect, params: PatternParams): Cell[][];
  evolve(current: Cell[][], steps: number): Cell[][];
  getParams(): PatternParams;
}

// Grid management
class GridManager {
  subdivideCanvas(canvas: CanvasState, config: SubdivisionConfig): GridZone[];
  applyPatterns(zones: GridZone[], algorithms: PatternGenerator[]): void;
  evolveGrid(steps: number): void;
}

// Generation history
class GenerationHistory {
  recordGeneration(grid: GridZone[], algorithms: PatternAlgorithm[]): void;
  reproduceGeneration(historyId: string): void;
  exportScript(): string;
}
```

### 7.2 Integration with Existing System

- **Extends CanvasState**: Add generation metadata and zone tracking
- **Enhances Tools**: Generator tool joins existing pencil/line/rect tools
- **Augments API**: Generation commands complement existing drawing API
- **Preserves Architecture**: Command pattern supports generative undo/redo

## 8. Post-MVP Extensions

### Advanced Features
- **3D ASCII Rendering**: Perspective grids and isometric compositions
- **Real-time Collaboration**: Multiple users editing same generated canvas
- **Pattern Marketplace**: Community sharing of generation algorithms
- **Video Export**: Record pattern evolution as video files
- **AI Pattern Training**: Learn from user editing patterns to improve generation

### Technical Enhancements
- **WebGL Acceleration**: GPU-based pattern generation for large canvases
- **Web Workers**: Background pattern computation
- **File Format Support**: Import/export structured ASCII art formats
- **Plugin System**: Custom pattern algorithm development
- **Mobile Interface**: Touch-optimized TUI for mobile devices

---

**Implementation Timeline**: 6 weeks to full MVP
**Target Platforms**: Modern web browsers with keyboard support
**Dependencies**: Play.core, existing TypeScript ASCII editor foundation
**Primary Use Cases**: Generative ASCII art creation, hybrid AI/human workflows, retro computing aesthetics

This PRD creates a unique fusion of Kim Asendorf's monogrid principles with practical ASCII art editing, wrapped in authentic MS-DOS brutalist aesthetics while maintaining the solid technical foundation you've already established.
