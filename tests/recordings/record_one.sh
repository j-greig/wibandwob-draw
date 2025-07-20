#!/bin/bash
# Quick script to record a single demo

# Parse arguments
TEST_NAME=${1}
FORMAT=${2:-gif}

# Show usage if no arguments
if [ -z "$TEST_NAME" ]; then
    echo "Usage: $0 <test_name> [format]"
    echo ""
    echo "Available tests:"
    ls tapes/*.tape | sed 's|tapes/||g' | sed 's|.tape||g' | sort
    echo ""
    echo "Formats: gif (default), mp4, webm"
    echo ""
    echo "Examples:"
    echo "  $0 test1_calligram        # Record test1 as GIF"
    echo "  $0 test1_calligram mp4    # Record test1 as MP4"
    echo "  $0 design_movements_demo  # Record full demo as GIF"
    exit 1
fi

# Validate format
case $FORMAT in
    gif|mp4|webm)
        ;;
    *)
        echo "Error: Invalid format: $FORMAT"
        echo "Valid formats: gif, mp4, webm"
        exit 1
        ;;
esac

# Check if tape file exists
TAPE_FILE="tapes/${TEST_NAME}.tape"
if [ ! -f "$TAPE_FILE" ]; then
    echo "Error: Tape file not found: $TAPE_FILE"
    echo ""
    echo "Available tapes:"
    ls tapes/*.tape | sed 's|tapes/||g' | sed 's|.tape||g'
    exit 1
fi

# Check VHS
if ! command -v vhs &> /dev/null; then
    echo "Error: VHS not installed (brew install vhs)"
    exit 1
fi

echo "Recording: $TEST_NAME -> $FORMAT"

# Create temporary tape with correct format
TEMP_TAPE=$(mktemp)
sed "s|^Output \"../outputs/[^\"]*\"|Output \"../outputs/${TEST_NAME}.${FORMAT}\"|g" "$TAPE_FILE" > "$TEMP_TAPE"

# Record
mkdir -p outputs
if vhs "$TEMP_TAPE"; then
    echo "SUCCESS: outputs/${TEST_NAME}.${FORMAT}"
    ls -la "outputs/${TEST_NAME}.${FORMAT}"
else
    echo "FAILED to record $TEST_NAME"
fi

# Cleanup
rm -f "$TEMP_TAPE"