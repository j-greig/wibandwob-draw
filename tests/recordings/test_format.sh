#!/bin/bash
# Test script to verify format modification works correctly

echo "🧪 Testing format modification..."

# Test the sed command on a sample tape file
test_tape="tapes/test1_calligram.tape"

if [ ! -f "$test_tape" ]; then
    echo "❌ Test tape file not found: $test_tape"
    exit 1
fi

echo "Original Output line:"
grep "^Output" "$test_tape"

echo ""
echo "Testing format modifications:"

for format in gif mp4 webm; do
    echo "Format: $format"
    base_name=$(basename "$test_tape" .tape)
    result=$(sed "s|^Output \"../outputs/[^\"]*\"|Output \"../outputs/${base_name}.${format}\"|g" "$test_tape" | grep "^Output")
    echo "  Result: $result"
done

echo ""
echo "✅ Format modification test complete"