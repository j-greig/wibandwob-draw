#!/bin/bash
# Simple shell script to record all VHS tapes with optional format parameter

# Parse command line arguments
FORMAT=${1:-gif}  # Default to gif if no argument provided

# Validate format
case $FORMAT in
    gif|mp4|webm)
        ;;
    *)
        echo "❌ Invalid format: $FORMAT"
        echo "Valid formats: gif, mp4, webm"
        echo "Usage: $0 [gif|mp4|webm]"
        exit 1
        ;;
esac

echo "🎬 WibWob Draw VHS Recording Suite"
echo "=================================="
echo "📝 Output format: $FORMAT"

# Show usage if help requested
if [ "$1" = "-h" ] || [ "$1" = "--help" ]; then
    echo ""
    echo "Usage: $0 [format]"
    echo "  format: gif, mp4, webm (default: gif)"
    echo ""
    echo "Environment variables:"
    echo "  DEBUG=1  Enable debug output"
    echo ""
    echo "Examples:"
    echo "  $0           # Record as GIF"
    echo "  $0 mp4       # Record as MP4"
    echo "  DEBUG=1 $0   # Record with debug output"
    exit 0
fi

# Check if VHS is installed
if ! command -v vhs &> /dev/null; then
    echo "❌ VHS is not installed. Please install VHS first:"
    echo "   Visit: https://github.com/charmbracelet/vhs"
    echo "   macOS: brew install vhs"
    exit 1
fi

echo "✅ VHS found: $(vhs --version)"

# Check if we're in the right directory
if [ ! -d "tapes" ]; then
    echo "❌ Tapes directory not found. Run from tests/recordings/"
    exit 1
fi

# Count tape files
TAPE_COUNT=$(find tapes -name "*.tape" | wc -l | tr -d ' ')
echo "📼 Found $TAPE_COUNT tape files"

if [ $TAPE_COUNT -eq 0 ]; then
    echo "❌ No .tape files found in tapes/ directory"
    exit 1
fi

# Create outputs directory if it doesn't exist
mkdir -p outputs

echo ""
echo "🎥 Starting recordings..."

# Function to create temporary tape file with specified format
create_temp_tape() {
    local original_tape="$1"
    local format="$2"
    local temp_tape=$(mktemp)
    
    # Get the base name without extension
    local base_name=$(basename "$original_tape" .tape)
    
    # Replace the Output line with the new format
    # Use more specific regex to match the exact Output pattern
    sed "s|^Output \"outputs/[^\"]*\"|Output \"outputs/${base_name}.${format}\"|g" "$original_tape" > "$temp_tape"
    
    # Debug: Check if the replacement worked
    if [ "$DEBUG" = "1" ]; then
        echo "DEBUG: Original Output line:"
        grep "^Output" "$original_tape" || echo "No Output line found in original"
        echo "DEBUG: Modified Output line:"
        grep "^Output" "$temp_tape" || echo "No Output line found in temp"
    fi
    
    echo "$temp_tape"
}

# Record each tape file
SUCCESS=0
FAILED=0

for tape_file in tapes/*.tape; do
    if [ -f "$tape_file" ]; then
        tape_name=$(basename "$tape_file")
        echo "Recording: $tape_name (format: $FORMAT)"
        
        # Create temporary tape file with correct output format
        temp_tape=$(create_temp_tape "$tape_file" "$FORMAT")
        
        if vhs "$temp_tape"; then
            echo "✅ Successfully recorded: $tape_name → $FORMAT"
            ((SUCCESS++))
        else
            echo "❌ Error recording: $tape_name"
            ((FAILED++))
        fi
        
        # Clean up temporary file
        rm -f "$temp_tape"
        echo ""
    fi
done

echo "📊 Recording Summary:"
echo "   ✅ Successful: $SUCCESS"
echo "   ❌ Failed: $FAILED"
echo "   📁 Check outputs/ for generated .$FORMAT files"

# List generated files of the specified format
if [ -d "outputs" ] && [ "$(ls -A outputs/*.$FORMAT 2>/dev/null)" ]; then
    echo ""
    echo "🎬 Generated .$FORMAT files:"
    ls -la outputs/*.$FORMAT 2>/dev/null
else
    echo ""
    echo "⚠️  No .$FORMAT output files found"
fi