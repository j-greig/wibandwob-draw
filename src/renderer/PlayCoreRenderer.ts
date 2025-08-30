import { CanvasState } from '../core/CanvasState';
import { DOS_PALETTE, Point } from '../core/types';

export interface RendererConfig {
    container: HTMLElement;
    canvasState: CanvasState;
    cellWidth?: number;
    cellHeight?: number;
}

export class PlayCoreRenderer {
    private container: HTMLElement;
    private canvasElement: HTMLPreElement;
    private canvasState: CanvasState;
    private cellWidth: number;
    private cellHeight: number;
    private cursorPosition: Point | null = null;
    private showCursor: boolean = true;
    private cursorBlinkInterval: number | null = null;

    constructor(config: RendererConfig) {
        this.container = config.container;
        this.canvasState = config.canvasState;
        this.cellWidth = config.cellWidth || 10;
        this.cellHeight = config.cellHeight || 20;

        this.canvasElement = this.createCanvasElement();
        this.container.appendChild(this.canvasElement);
        
        this.startCursorBlink();
        this.render();
    }

    private createCanvasElement(): HTMLPreElement {
        const pre = document.createElement('pre');
        pre.className = 'ascii-canvas';
        pre.style.margin = '0';
        pre.style.padding = '8px';
        pre.style.border = '2px solid #c0c0c0';
        pre.style.display = 'inline-block';
        return pre;
    }

    private startCursorBlink(): void {
        this.cursorBlinkInterval = window.setInterval(() => {
            this.showCursor = !this.showCursor;
            if (this.cursorPosition) {
                this.render();
            }
        }, 500);
    }

    setCursorPosition(x: number, y: number): void {
        this.cursorPosition = { x, y };
        this.showCursor = true;
        this.render();
    }

    hideCursor(): void {
        this.cursorPosition = null;
        this.render();
    }

    render(): void {
        const cells = this.canvasState.getCells();
        const width = this.canvasState.getWidth();
        const height = this.canvasState.getHeight();
        
        // Create HTML representation with span elements for colors
        const lines: string[] = [];
        
        for (let y = 0; y < height; y++) {
            let line = '';
            let currentFg = -1;
            let currentBg = -1;
            let spanOpen = false;
            
            for (let x = 0; x < width; x++) {
                const cell = cells[y][x];
                let char = cell.char;
                let fg = cell.fgColor;
                let bg = cell.bgColor;
                
                // Handle cursor overlay
                if (this.cursorPosition && 
                    this.cursorPosition.x === x && 
                    this.cursorPosition.y === y && 
                    this.showCursor) {
                    // Invert colors for cursor
                    [fg, bg] = [bg, fg];
                    if (char === ' ') char = '█';
                }
                
                // Check if we need a new span
                if (fg !== currentFg || bg !== currentBg) {
                    if (spanOpen) {
                        line += '</span>';
                    }
                    
                    const fgColor = DOS_PALETTE[fg];
                    const bgColor = DOS_PALETTE[bg];
                    line += `<span style="color:${fgColor};background:${bgColor}">`;
                    spanOpen = true;
                    currentFg = fg;
                    currentBg = bg;
                }
                
                // Escape HTML characters
                char = this.escapeHtml(char);
                line += char;
            }
            
            if (spanOpen) {
                line += '</span>';
            }
            lines.push(line);
        }
        
        this.canvasElement.innerHTML = lines.join('\n');
    }

    private escapeHtml(char: string): string {
        const map: { [key: string]: string } = {
            '&': '&amp;',
            '<': '&lt;',
            '>': '&gt;',
            '"': '&quot;',
            "'": '&#39;'
        };
        return map[char] || char;
    }

    getCanvasElement(): HTMLElement {
        return this.canvasElement;
    }

    // Convert screen coordinates to cell coordinates
    screenToCell(screenX: number, screenY: number): Point | null {
        const rect = this.canvasElement.getBoundingClientRect();
        const x = screenX - rect.left;
        const y = screenY - rect.top;
        
        // Get computed styles to account for actual rendered size
        const computed = window.getComputedStyle(this.canvasElement);
        const lineHeight = parseFloat(computed.lineHeight) || this.cellHeight;
        const charWidth = this.cellWidth; // This is approximate
        
        const cellX = Math.floor(x / charWidth);
        const cellY = Math.floor(y / lineHeight);
        
        if (this.canvasState.isInBounds(cellX, cellY)) {
            return { x: cellX, y: cellY };
        }
        return null;
    }

    destroy(): void {
        if (this.cursorBlinkInterval) {
            clearInterval(this.cursorBlinkInterval);
        }
        this.container.removeChild(this.canvasElement);
    }
}