# VHS Tape Script for 19th Century Calligram Test
# This script automates the recording of Test 1: Calligram Movement

# Configure the terminal
Set FontSize 14
Set Width 1200
Set Height 800
Set Theme "Molokai"
Set Padding 20
Set Margin 10

# Set output
Output "outputs/test1_calligram.gif"

# Navigate to the test directory
Type "cd ../test_advanced"
Enter
Sleep 500ms

# Show the test command
Type "python test_design_movements.py test 1"
Sleep 1s
Enter

# Wait for the test to complete (3 seconds from the test + buffer)
Sleep 4s

# Show the generated files
Type "ls -la outputs/"
Enter
Sleep 1s

# Preview the text output
Type "head -20 outputs/test1_calligram_movement.txt"
Enter
Sleep 2s

# Final pause
Sleep 1s