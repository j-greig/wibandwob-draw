import { DOSColor } from '../core/types';

export interface MenuItem {
    label: string;
    shortcut?: string;
    action?: () => void;
    submenu?: MenuItem[];
}

export class UIManager {
    private container: HTMLElement;
    private menuBar: HTMLElement;
    private statusBar: HTMLElement;
    private canvasContainer: HTMLElement;
    private toolPalette: HTMLElement;

    constructor(container: HTMLElement) {
        this.container = container;
        this.container.innerHTML = '';
        
        this.menuBar = this.createMenuBar();
        this.canvasContainer = this.createCanvasContainer();
        this.statusBar = this.createStatusBar();
        this.toolPalette = this.createToolPalette();
        
        this.setupLayout();
    }

    private createMenuBar(): HTMLElement {
        const menuBar = document.createElement('div');
        menuBar.className = 'menu-bar';
        
        const menus = [
            { label: 'File', shortcut: 'Alt+F' },
            { label: 'Edit', shortcut: 'Alt+E' },
            { label: 'Tools', shortcut: 'Alt+T' },
            { label: 'View', shortcut: 'Alt+V' }
        ];
        
        menus.forEach(menu => {
            const item = document.createElement('span');
            item.className = 'menu-item';
            item.textContent = menu.label;
            item.title = menu.shortcut;
            menuBar.appendChild(item);
        });
        
        return menuBar;
    }

    private createCanvasContainer(): HTMLElement {
        const container = document.createElement('div');
        container.id = 'canvas-container';
        return container;
    }

    private createStatusBar(): HTMLElement {
        const statusBar = document.createElement('div');
        statusBar.className = 'status-bar';
        
        const position = document.createElement('span');
        position.id = 'cursor-position';
        position.textContent = 'X:00 Y:00';
        
        const tool = document.createElement('span');
        tool.id = 'current-tool';
        tool.textContent = 'PENCIL';
        
        statusBar.appendChild(position);
        statusBar.appendChild(tool);
        
        return statusBar;
    }

    private createToolPalette(): HTMLElement {
        const palette = document.createElement('div');
        palette.className = 'tool-palette';
        
        const tools = [
            { icon: '✏', name: 'pencil', key: 'P' },
            { icon: '/', name: 'line', key: 'L' },
            { icon: '□', name: 'rect', key: 'R' },
            { icon: '▓', name: 'fill', key: 'F' },
            { icon: 'T', name: 'text', key: 'T' },
            { icon: '▣', name: 'select', key: 'S' }
        ];
        
        tools.forEach((tool, index) => {
            const button = document.createElement('div');
            button.className = 'tool-button';
            if (index === 0) button.classList.add('active');
            button.textContent = tool.icon;
            button.title = `${tool.name} (${tool.key})`;
            button.dataset.tool = tool.name;
            palette.appendChild(button);
        });
        
        return palette;
    }

    private setupLayout(): void {
        this.container.appendChild(this.menuBar);
        this.container.appendChild(this.canvasContainer);
        this.canvasContainer.appendChild(this.toolPalette);
        this.container.appendChild(this.statusBar);
    }

    getCanvasContainer(): HTMLElement {
        return this.canvasContainer;
    }

    updateCursorPosition(x: number, y: number): void {
        const element = document.getElementById('cursor-position');
        if (element) {
            element.textContent = `X:${x.toString().padStart(2, '0')} Y:${y.toString().padStart(2, '0')}`;
        }
    }

    updateCurrentTool(toolName: string): void {
        const element = document.getElementById('current-tool');
        if (element) {
            element.textContent = toolName.toUpperCase();
        }
        
        // Update active tool button
        this.toolPalette.querySelectorAll('.tool-button').forEach(button => {
            button.classList.remove('active');
            if (button.getAttribute('data-tool') === toolName) {
                button.classList.add('active');
            }
        });
    }

    getToolButtons(): NodeListOf<HTMLElement> {
        return this.toolPalette.querySelectorAll('.tool-button');
    }
}