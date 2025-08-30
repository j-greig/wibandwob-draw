import { Cell, CanvasConfig, Point, Rect, DOSColor } from './types';

export class CanvasState {
    private cells: Cell[][];
    private width: number;
    private height: number;
    private defaultCell: Cell;

    constructor(config: CanvasConfig) {
        this.width = config.width;
        this.height = config.height;
        this.defaultCell = {
            char: config.defaultChar || ' ',
            fgColor: config.defaultFgColor ?? DOSColor.LIGHT_GRAY,
            bgColor: config.defaultBgColor ?? DOSColor.BLACK
        };

        this.cells = this.createEmptyGrid();
    }

    private createEmptyGrid(): Cell[][] {
        const grid: Cell[][] = [];
        for (let y = 0; y < this.height; y++) {
            grid[y] = [];
            for (let x = 0; x < this.width; x++) {
                grid[y][x] = { ...this.defaultCell };
            }
        }
        return grid;
    }

    getCell(x: number, y: number): Cell | null {
        if (!this.isInBounds(x, y)) return null;
        return { ...this.cells[y][x] };
    }

    setCell(x: number, y: number, cell: Partial<Cell>): boolean {
        if (!this.isInBounds(x, y)) return false;
        
        const currentCell = this.cells[y][x];
        this.cells[y][x] = {
            char: cell.char ?? currentCell.char,
            fgColor: cell.fgColor ?? currentCell.fgColor,
            bgColor: cell.bgColor ?? currentCell.bgColor
        };
        return true;
    }

    setChar(x: number, y: number, char: string): boolean {
        return this.setCell(x, y, { char });
    }

    clear(): void {
        this.cells = this.createEmptyGrid();
    }

    clearRect(rect: Rect): void {
        for (let y = rect.y; y < rect.y + rect.height && y < this.height; y++) {
            for (let x = rect.x; x < rect.x + rect.width && x < this.width; x++) {
                if (this.isInBounds(x, y)) {
                    this.cells[y][x] = { ...this.defaultCell };
                }
            }
        }
    }

    getRegion(rect: Rect): Cell[][] | null {
        const region: Cell[][] = [];
        for (let y = 0; y < rect.height; y++) {
            region[y] = [];
            for (let x = 0; x < rect.width; x++) {
                const cell = this.getCell(rect.x + x, rect.y + y);
                if (cell) {
                    region[y][x] = cell;
                } else {
                    region[y][x] = { ...this.defaultCell };
                }
            }
        }
        return region;
    }

    setRegion(x: number, y: number, region: Cell[][]): boolean {
        if (!region || region.length === 0) return false;
        
        for (let ry = 0; ry < region.length; ry++) {
            for (let rx = 0; rx < region[ry].length; rx++) {
                this.setCell(x + rx, y + ry, region[ry][rx]);
            }
        }
        return true;
    }

    isInBounds(x: number, y: number): boolean {
        return x >= 0 && x < this.width && y >= 0 && y < this.height;
    }

    getWidth(): number {
        return this.width;
    }

    getHeight(): number {
        return this.height;
    }

    // Get entire canvas as 2D array
    getCells(): Cell[][] {
        return this.cells.map(row => row.map(cell => ({ ...cell })));
    }

    // Export as plain text (no colors)
    toText(): string {
        return this.cells.map(row => row.map(cell => cell.char).join('')).join('\n');
    }

    // Export as ANSI escaped text (with colors)
    toANSI(): string {
        const lines: string[] = [];
        for (const row of this.cells) {
            let line = '';
            for (const cell of row) {
                // ANSI escape codes for 16-color palette
                const fg = cell.fgColor < 8 ? 30 + cell.fgColor : 90 + (cell.fgColor - 8);
                const bg = cell.bgColor < 8 ? 40 + cell.bgColor : 100 + (cell.bgColor - 8);
                line += `\x1b[${fg};${bg}m${cell.char}`;
            }
            line += '\x1b[0m'; // Reset at end of line
            lines.push(line);
        }
        return lines.join('\n');
    }

    // Clone the entire state
    clone(): CanvasState {
        const config: CanvasConfig = {
            width: this.width,
            height: this.height,
            defaultChar: this.defaultCell.char,
            defaultFgColor: this.defaultCell.fgColor,
            defaultBgColor: this.defaultCell.bgColor
        };
        const newState = new CanvasState(config);
        newState.cells = this.cells.map(row => row.map(cell => ({ ...cell })));
        return newState;
    }
}