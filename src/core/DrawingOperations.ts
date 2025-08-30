import { CanvasState } from './CanvasState';
import { Cell, Point, Rect } from './types';

export interface DrawResult {
    success: boolean;
    message?: string;
}

export class DrawingOperations {
    constructor(private canvasState: CanvasState) {}

    // Basic pixel/character operations
    setPixel(x: number, y: number, char: string, fgColor?: number, bgColor?: number): DrawResult {
        const cell: Partial<Cell> = { char };
        if (fgColor !== undefined) cell.fgColor = fgColor;
        if (bgColor !== undefined) cell.bgColor = bgColor;
        
        const success = this.canvasState.setCell(x, y, cell);
        return {
            success,
            message: success ? undefined : `Coordinates (${x}, ${y}) out of bounds`
        };
    }

    // Draw a line using Bresenham's algorithm
    drawLine(x0: number, y0: number, x1: number, y1: number, char: string, fgColor?: number, bgColor?: number): DrawResult {
        const dx = Math.abs(x1 - x0);
        const dy = Math.abs(y1 - y0);
        const sx = x0 < x1 ? 1 : -1;
        const sy = y0 < y1 ? 1 : -1;
        let err = dx - dy;

        let x = x0;
        let y = y0;

        while (true) {
            this.setPixel(x, y, char, fgColor, bgColor);

            if (x === x1 && y === y1) break;

            const e2 = 2 * err;
            if (e2 > -dy) {
                err -= dy;
                x += sx;
            }
            if (e2 < dx) {
                err += dx;
                y += sy;
            }
        }

        return { success: true };
    }

    // Draw a rectangle outline
    drawRect(x: number, y: number, width: number, height: number, style: 'single' | 'double' | 'ascii' = 'single', fgColor?: number, bgColor?: number): DrawResult {
        const chars = this.getRectChars(style);
        
        // Draw corners
        this.setPixel(x, y, chars.topLeft, fgColor, bgColor);
        this.setPixel(x + width - 1, y, chars.topRight, fgColor, bgColor);
        this.setPixel(x, y + height - 1, chars.bottomLeft, fgColor, bgColor);
        this.setPixel(x + width - 1, y + height - 1, chars.bottomRight, fgColor, bgColor);
        
        // Draw horizontal lines
        for (let i = 1; i < width - 1; i++) {
            this.setPixel(x + i, y, chars.horizontal, fgColor, bgColor);
            this.setPixel(x + i, y + height - 1, chars.horizontal, fgColor, bgColor);
        }
        
        // Draw vertical lines
        for (let i = 1; i < height - 1; i++) {
            this.setPixel(x, y + i, chars.vertical, fgColor, bgColor);
            this.setPixel(x + width - 1, y + i, chars.vertical, fgColor, bgColor);
        }
        
        return { success: true };
    }

    // Fill a rectangle
    fillRect(x: number, y: number, width: number, height: number, char: string, fgColor?: number, bgColor?: number): DrawResult {
        for (let dy = 0; dy < height; dy++) {
            for (let dx = 0; dx < width; dx++) {
                this.setPixel(x + dx, y + dy, char, fgColor, bgColor);
            }
        }
        return { success: true };
    }

    // Flood fill algorithm
    floodFill(x: number, y: number, fillChar: string, fillFgColor?: number, fillBgColor?: number): DrawResult {
        const targetCell = this.canvasState.getCell(x, y);
        if (!targetCell) {
            return { success: false, message: 'Starting position out of bounds' };
        }

        // Don't fill if target is same as fill
        if (targetCell.char === fillChar && 
            (fillFgColor === undefined || targetCell.fgColor === fillFgColor) &&
            (fillBgColor === undefined || targetCell.bgColor === fillBgColor)) {
            return { success: true };
        }

        const stack: Point[] = [{ x, y }];
        const visited = new Set<string>();

        while (stack.length > 0) {
            const point = stack.pop()!;
            const key = `${point.x},${point.y}`;
            
            if (visited.has(key)) continue;
            visited.add(key);

            const cell = this.canvasState.getCell(point.x, point.y);
            if (!cell) continue;

            // Check if this cell matches the target
            if (cell.char !== targetCell.char || 
                cell.fgColor !== targetCell.fgColor || 
                cell.bgColor !== targetCell.bgColor) {
                continue;
            }

            // Fill this cell
            this.setPixel(point.x, point.y, fillChar, fillFgColor, fillBgColor);

            // Add neighbors to stack
            stack.push({ x: point.x + 1, y: point.y });
            stack.push({ x: point.x - 1, y: point.y });
            stack.push({ x: point.x, y: point.y + 1 });
            stack.push({ x: point.x, y: point.y - 1 });
        }

        return { success: true };
    }

    // Write text horizontally
    writeText(x: number, y: number, text: string, fgColor?: number, bgColor?: number): DrawResult {
        for (let i = 0; i < text.length; i++) {
            const result = this.setPixel(x + i, y, text[i], fgColor, bgColor);
            if (!result.success) {
                return { success: false, message: `Text extends beyond canvas at position ${i}` };
            }
        }
        return { success: true };
    }

    // Clear entire canvas
    clear(): DrawResult {
        this.canvasState.clear();
        return { success: true };
    }

    // Clear a rectangular area
    clearArea(rect: Rect): DrawResult {
        this.canvasState.clearRect(rect);
        return { success: true };
    }

    private getRectChars(style: 'single' | 'double' | 'ascii') {
        switch (style) {
            case 'double':
                return {
                    topLeft: '╔',
                    topRight: '╗',
                    bottomLeft: '╚',
                    bottomRight: '╝',
                    horizontal: '═',
                    vertical: '║'
                };
            case 'ascii':
                return {
                    topLeft: '+',
                    topRight: '+',
                    bottomLeft: '+',
                    bottomRight: '+',
                    horizontal: '-',
                    vertical: '|'
                };
            case 'single':
            default:
                return {
                    topLeft: '┌',
                    topRight: '┐',
                    bottomLeft: '└',
                    bottomRight: '┘',
                    horizontal: '─',
                    vertical: '│'
                };
        }
    }
}