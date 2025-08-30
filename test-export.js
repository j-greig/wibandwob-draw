// Quick test to verify export functionality
const { CanvasState } = require('./dist/core/CanvasState');
const { DrawingOperations } = require('./dist/core/DrawingOperations');

// Create a small test canvas
const canvasState = new CanvasState({
    width: 40,
    height: 10,
    defaultChar: ' ',
    defaultFgColor: 7,
    defaultBgColor: 0
});

const drawOps = new DrawingOperations(canvasState);

// Draw a test pattern
drawOps.drawRect(5, 2, 30, 6, 'double', 15);
drawOps.writeText(10, 4, 'ASCII ART TEST', 14);
drawOps.fillRect(2, 8, 36, 1, '═', 3);

// Export as plain text
console.log('Plain text export:');
console.log('==================');
console.log(canvasState.toText());

// Export as ANSI
console.log('\nANSI export (with colors):');
console.log('==========================');
console.log(canvasState.toANSI());