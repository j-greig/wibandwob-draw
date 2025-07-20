#!/bin/bash
# Check VHS recording status

echo "🎬 VHS Recording Status"
echo "======================"

# Check VHS installation
if command -v vhs &> /dev/null; then
    echo "✅ VHS installed: $(vhs --version)"
else
    echo "❌ VHS not installed"
    echo "   Install: https://github.com/charmbracelet/vhs"
    echo "   macOS: brew install vhs"
fi

# Check dependencies
echo ""
echo "📋 Dependencies:"
if command -v ttyd &> /dev/null; then
    echo "✅ ttyd: $(ttyd --version 2>&1 | head -1)"
else
    echo "❌ ttyd not found (brew install ttyd)"
fi

if command -v ffmpeg &> /dev/null; then
    echo "✅ ffmpeg: $(ffmpeg -version 2>&1 | head -1 | cut -d' ' -f3)"
else
    echo "❌ ffmpeg not found (brew install ffmpeg)"
fi

# Check tape files
echo ""
if [ -d "tapes" ]; then
    TAPE_COUNT=$(find tapes -name "*.tape" | wc -l | tr -d ' ')
    echo "📼 Found $TAPE_COUNT tape files:"
    for tape in tapes/*.tape; do
        if [ -f "$tape" ]; then
            echo "   - $(basename "$tape")"
        fi
    done
else
    echo "📼 No tapes directory found"
fi

# Check output files
echo ""
if [ -d "outputs" ]; then
    OUTPUT_COUNT=$(find outputs -type f | wc -l | tr -d ' ')
    echo "🎥 Found $OUTPUT_COUNT output files:"
    if [ $OUTPUT_COUNT -gt 0 ]; then
        ls -la outputs/ | head -10
        if [ $OUTPUT_COUNT -gt 8 ]; then
            echo "   ... and $((OUTPUT_COUNT - 8)) more"
        fi
    fi
else
    echo "🎥 No outputs directory found"
fi

echo ""
echo "🚀 Ready to record! Run: ./record_all.sh"