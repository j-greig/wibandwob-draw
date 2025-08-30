import { CanvasState } from './core/CanvasState';
import { PlayCoreRenderer } from './renderer/PlayCoreRenderer';
import { DrawingOperations } from './core/DrawingOperations';
import { UIManager } from './ui/UIManager';
import { DOSColor, CanvasConfig } from './core/types';

class ASCIIArtEditor {
    private canvasState: CanvasState;
    private renderer: PlayCoreRenderer;
    private drawOps: DrawingOperations;
    private ui: UIManager;
    private currentTool: string = 'pencil';
    private currentChar: string = '█';
    private currentFgColor: number = DOSColor.WHITE;
    private currentBgColor: number = DOSColor.BLACK;
    private isDrawing: boolean = false;
    private lastPoint: { x: number, y: number } | null = null;
    private startPoint: { x: number, y: number } | null = null;
    private previewCanvas: CanvasState | null = null;
    private isTyping: boolean = false;
    private textPosition: { x: number, y: number } | null = null;
    private selectionStart: { x: number, y: number } | null = null;
    private selectionEnd: { x: number, y: number } | null = null;
    private clipboard: any[][] | null = null;

    constructor() {
        const appContainer = document.getElementById('app');
        if (!appContainer) throw new Error('App container not found');

        // Initialize UI
        this.ui = new UIManager(appContainer);

        // Initialize canvas state (80x25 classic DOS size)
        const config: CanvasConfig = {
            width: 80,
            height: 25,
            defaultChar: ' ',
            defaultFgColor: DOSColor.LIGHT_GRAY,
            defaultBgColor: DOSColor.BLACK
        };
        this.canvasState = new CanvasState(config);

        // Initialize renderer
        this.renderer = new PlayCoreRenderer({
            container: this.ui.getCanvasContainer(),
            canvasState: this.canvasState
        });

        // Initialize drawing operations
        this.drawOps = new DrawingOperations(this.canvasState);

        // Setup event handlers
        this.setupEventHandlers();

        // Initial test drawing
        this.testInitialDrawing();
    }

    private setupEventHandlers(): void {
        const canvas = this.renderer.getCanvasElement();

        // Mouse events
        canvas.addEventListener('mousedown', (e) => this.handleMouseDown(e));
        canvas.addEventListener('mousemove', (e) => this.handleMouseMove(e));
        canvas.addEventListener('mouseup', (e) => this.handleMouseUp(e));
        canvas.addEventListener('mouseleave', (e) => this.handleMouseLeave(e));

        // Keyboard events
        document.addEventListener('keydown', (e) => this.handleKeyDown(e));

        // Tool palette clicks
        this.ui.getToolButtons().forEach(button => {
            button.addEventListener('click', () => {
                const tool = button.dataset.tool;
                if (tool) {
                    this.currentTool = tool;
                    this.ui.updateCurrentTool(tool);
                }
            });
        });
    }

    private handleMouseDown(e: MouseEvent): void {
        const point = this.renderer.screenToCell(e.clientX, e.clientY);
        if (!point) return;

        this.isDrawing = true;
        this.startPoint = point;
        this.lastPoint = point;

        switch (this.currentTool) {
            case 'pencil':
                this.drawOps.setPixel(point.x, point.y, this.currentChar, this.currentFgColor, this.currentBgColor);
                this.renderer.render();
                break;
            
            case 'line':
            case 'rect':
                // Store starting point for these tools
                this.previewCanvas = this.canvasState.clone();
                break;
            
            case 'fill':
                this.drawOps.floodFill(point.x, point.y, this.currentChar, this.currentFgColor, this.currentBgColor);
                this.renderer.render();
                this.isDrawing = false;
                break;
            
            case 'text':
                this.textPosition = point;
                this.isTyping = true;
                this.isDrawing = false;
                break;
            
            case 'select':
                this.selectionStart = point;
                this.selectionEnd = null;
                break;
        }
    }

    private handleMouseMove(e: MouseEvent): void {
        const point = this.renderer.screenToCell(e.clientX, e.clientY);
        if (!point) return;

        // Update cursor position in status bar
        this.ui.updateCursorPosition(point.x, point.y);
        this.renderer.setCursorPosition(point.x, point.y);

        if (!this.isDrawing) return;

        switch (this.currentTool) {
            case 'pencil':
                if (this.lastPoint && (this.lastPoint.x !== point.x || this.lastPoint.y !== point.y)) {
                    this.drawOps.drawLine(
                        this.lastPoint.x, this.lastPoint.y,
                        point.x, point.y,
                        this.currentChar, this.currentFgColor, this.currentBgColor
                    );
                    this.renderer.render();
                    this.lastPoint = point;
                }
                break;
            
            case 'line':
                if (this.startPoint && this.previewCanvas) {
                    // Restore canvas state from preview
                    const cells = this.previewCanvas.getCells();
                    for (let y = 0; y < cells.length; y++) {
                        for (let x = 0; x < cells[y].length; x++) {
                            this.canvasState.setCell(x, y, cells[y][x]);
                        }
                    }
                    
                    // Draw line preview
                    this.drawOps.drawLine(
                        this.startPoint.x, this.startPoint.y,
                        point.x, point.y,
                        this.currentChar, this.currentFgColor, this.currentBgColor
                    );
                    this.renderer.render();
                }
                break;
            
            case 'rect':
                if (this.startPoint && this.previewCanvas) {
                    // Restore canvas state from preview
                    const cells = this.previewCanvas.getCells();
                    for (let y = 0; y < cells.length; y++) {
                        for (let x = 0; x < cells[y].length; x++) {
                            this.canvasState.setCell(x, y, cells[y][x]);
                        }
                    }
                    
                    // Calculate rectangle dimensions
                    const x = Math.min(this.startPoint.x, point.x);
                    const y = Math.min(this.startPoint.y, point.y);
                    const width = Math.abs(point.x - this.startPoint.x) + 1;
                    const height = Math.abs(point.y - this.startPoint.y) + 1;
                    
                    // Draw rectangle preview
                    if (e.shiftKey) {
                        // Filled rectangle with shift
                        this.drawOps.fillRect(x, y, width, height, this.currentChar, this.currentFgColor, this.currentBgColor);
                    } else {
                        // Outline rectangle
                        this.drawOps.drawRect(x, y, width, height, 'single', this.currentFgColor, this.currentBgColor);
                    }
                    this.renderer.render();
                }
                break;
            
            case 'select':
                if (this.selectionStart) {
                    this.selectionEnd = point;
                    this.drawSelection();
                }
                break;
        }
    }

    private handleMouseUp(e: MouseEvent): void {
        const point = this.renderer.screenToCell(e.clientX, e.clientY);
        
        if (this.currentTool === 'line' || this.currentTool === 'rect') {
            // Finalize the drawing
            this.previewCanvas = null;
        }
        
        if (this.currentTool === 'select' && this.selectionStart && this.selectionEnd) {
            // Selection is complete
            console.log('Selection complete:', this.selectionStart, this.selectionEnd);
        }
        
        this.isDrawing = false;
        this.lastPoint = null;
        this.startPoint = null;
    }

    private handleMouseLeave(e: MouseEvent): void {
        this.isDrawing = false;
        this.lastPoint = null;
        this.renderer.hideCursor();
    }

    private handleKeyDown(e: KeyboardEvent): void {
        // Handle text input when in text mode
        if (this.isTyping && this.textPosition) {
            if (e.key === 'Escape') {
                this.isTyping = false;
                this.textPosition = null;
                return;
            } else if (e.key === 'Enter') {
                this.textPosition.y++;
                this.textPosition.x = this.startPoint?.x || 0;
                return;
            } else if (e.key === 'Backspace') {
                if (this.textPosition.x > 0) {
                    this.textPosition.x--;
                    this.drawOps.setPixel(this.textPosition.x, this.textPosition.y, ' ', this.currentFgColor, this.currentBgColor);
                    this.renderer.render();
                }
                return;
            } else if (e.key.length === 1) {
                // Type the character
                this.drawOps.setPixel(this.textPosition.x, this.textPosition.y, e.key, this.currentFgColor, this.currentBgColor);
                this.textPosition.x++;
                this.renderer.render();
                return;
            }
        }

        // Copy/Paste for selection
        if (e.ctrlKey || e.metaKey) {
            if (e.key === 'c' && this.selectionStart && this.selectionEnd) {
                this.copySelection();
                return;
            } else if (e.key === 'v' && this.clipboard) {
                this.pasteClipboard();
                return;
            } else if (e.key === 'x' && this.selectionStart && this.selectionEnd) {
                this.copySelection();
                this.deleteSelection();
                return;
            }
        }

        // Tool shortcuts (don't switch tools if typing)
        if (!this.isTyping) {
            switch (e.key.toLowerCase()) {
                case 'p':
                    this.currentTool = 'pencil';
                    this.ui.updateCurrentTool('pencil');
                    break;
                case 'l':
                    this.currentTool = 'line';
                    this.ui.updateCurrentTool('line');
                    break;
                case 'r':
                    this.currentTool = 'rect';
                    this.ui.updateCurrentTool('rect');
                    break;
                case 'f':
                    this.currentTool = 'fill';
                    this.ui.updateCurrentTool('fill');
                    break;
                case 't':
                    this.currentTool = 'text';
                    this.ui.updateCurrentTool('text');
                    break;
                case 's':
                    this.currentTool = 'select';
                    this.ui.updateCurrentTool('select');
                    break;
            }
        }

        // Character selection (number keys)
        if (e.key >= '1' && e.key <= '9' && !this.isTyping) {
            const chars = ['█', '▓', '▒', '░', '│', '─', '┼', '*', '#'];
            const index = parseInt(e.key) - 1;
            if (index < chars.length) {
                this.currentChar = chars[index];
            }
        }

        // Clear canvas (Ctrl+N)
        if (e.ctrlKey && e.key === 'n') {
            e.preventDefault();
            this.drawOps.clear();
            this.renderer.render();
        }
    }

    private drawSelection(): void {
        if (!this.selectionStart || !this.selectionEnd) return;
        
        const x1 = Math.min(this.selectionStart.x, this.selectionEnd.x);
        const y1 = Math.min(this.selectionStart.y, this.selectionEnd.y);
        const x2 = Math.max(this.selectionStart.x, this.selectionEnd.x);
        const y2 = Math.max(this.selectionStart.y, this.selectionEnd.y);
        
        // Visual feedback for selection (could be improved with dashed lines)
        this.renderer.render();
    }

    private copySelection(): void {
        if (!this.selectionStart || !this.selectionEnd) return;
        
        const x1 = Math.min(this.selectionStart.x, this.selectionEnd.x);
        const y1 = Math.min(this.selectionStart.y, this.selectionEnd.y);
        const x2 = Math.max(this.selectionStart.x, this.selectionEnd.x);
        const y2 = Math.max(this.selectionStart.y, this.selectionEnd.y);
        
        const width = x2 - x1 + 1;
        const height = y2 - y1 + 1;
        
        this.clipboard = this.canvasState.getRegion({ x: x1, y: y1, width, height });
        console.log('Copied to clipboard:', width, 'x', height);
    }

    private deleteSelection(): void {
        if (!this.selectionStart || !this.selectionEnd) return;
        
        const x1 = Math.min(this.selectionStart.x, this.selectionEnd.x);
        const y1 = Math.min(this.selectionStart.y, this.selectionEnd.y);
        const x2 = Math.max(this.selectionStart.x, this.selectionEnd.x);
        const y2 = Math.max(this.selectionStart.y, this.selectionEnd.y);
        
        const width = x2 - x1 + 1;
        const height = y2 - y1 + 1;
        
        this.canvasState.clearRect({ x: x1, y: y1, width, height });
        this.renderer.render();
    }

    private pasteClipboard(): void {
        if (!this.clipboard) return;
        
        // Paste at cursor position or 0,0
        const x = this.lastPoint?.x || 0;
        const y = this.lastPoint?.y || 0;
        
        this.canvasState.setRegion(x, y, this.clipboard);
        this.renderer.render();
    }

    private testInitialDrawing(): void {
        // Draw a test pattern to verify everything works
        
        // Title bar
        this.drawOps.fillRect(0, 0, 80, 1, '─', DOSColor.WHITE, DOSColor.BLUE);
        this.drawOps.writeText(35, 0, ' ASCII ART EDITOR ', DOSColor.YELLOW, DOSColor.BLUE);
        
        // Draw a sample box
        this.drawOps.drawRect(10, 5, 20, 10, 'double', DOSColor.LIGHT_CYAN);
        this.drawOps.writeText(12, 7, 'READY TO DRAW', DOSColor.WHITE);
        
        // Draw some patterns
        this.drawOps.fillRect(40, 5, 10, 5, '▓', DOSColor.DARK_GRAY);
        this.drawOps.fillRect(52, 5, 10, 5, '░', DOSColor.LIGHT_GRAY);
        
        // Draw color palette sample
        for (let i = 0; i < 16; i++) {
            this.drawOps.setPixel(5 + i * 2, 20, '█', i);
        }
        
        // Instructions
        this.drawOps.writeText(5, 22, 'P=Pencil L=Line R=Rect F=Fill T=Text S=Select', DOSColor.DARK_GRAY);
        this.drawOps.writeText(5, 23, '1-9=Change Char  Ctrl+N=Clear', DOSColor.DARK_GRAY);
        
        this.renderer.render();
    }
}

// Initialize the editor when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    new ASCIIArtEditor();
});