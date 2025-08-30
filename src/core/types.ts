// Core types for the ASCII art editor

export interface Cell {
    char: string;
    fgColor: number;  // 0-15 for DOS 16-color palette
    bgColor: number;  // 0-15 for DOS 16-color palette
}

export interface Point {
    x: number;
    y: number;
}

export interface Rect {
    x: number;
    y: number;
    width: number;
    height: number;
}

export interface CanvasConfig {
    width: number;
    height: number;
    defaultChar: string;
    defaultFgColor: number;
    defaultBgColor: number;
}

// DOS 16-color palette indices
export enum DOSColor {
    BLACK = 0,
    BLUE = 1,
    GREEN = 2,
    CYAN = 3,
    RED = 4,
    MAGENTA = 5,
    BROWN = 6,
    LIGHT_GRAY = 7,
    DARK_GRAY = 8,
    LIGHT_BLUE = 9,
    LIGHT_GREEN = 10,
    LIGHT_CYAN = 11,
    LIGHT_RED = 12,
    LIGHT_MAGENTA = 13,
    YELLOW = 14,
    WHITE = 15
}

// DOS palette RGB values
export const DOS_PALETTE: string[] = [
    '#000000', // BLACK
    '#0000AA', // BLUE
    '#00AA00', // GREEN
    '#00AAAA', // CYAN
    '#AA0000', // RED
    '#AA00AA', // MAGENTA
    '#AA5500', // BROWN
    '#AAAAAA', // LIGHT_GRAY
    '#555555', // DARK_GRAY
    '#5555FF', // LIGHT_BLUE
    '#55FF55', // LIGHT_GREEN
    '#55FFFF', // LIGHT_CYAN
    '#FF5555', // LIGHT_RED
    '#FF55FF', // LIGHT_MAGENTA
    '#FFFF55', // YELLOW
    '#FFFFFF'  // WHITE
];