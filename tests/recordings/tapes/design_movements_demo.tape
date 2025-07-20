# VHS Tape Script: Complete Design Movements Demo
# Records all 10 design movement tests for WibWob Draw

# Terminal configuration
Set FontSize 12
Set Width 1400
Set Height 900
Set Theme "Dracula"
Set Padding 25
Set Margin 15

# Output configuration
Output "outputs/design_movements_demo.gif"

# Navigate to advanced test directory
Type "cd tests/test_advanced"
Enter
Sleep 500ms

# Show available tests
Type "python test_design_movements.py test"
Enter
Sleep 2s

# Run Test 1: 19th Century Calligram
Type "1"
Enter
Sleep 4s

# Show brief pause between tests
Type "echo 'Test 1 Complete - Calligram Movement'"
Enter
Sleep 1s

# Run Test 2: Swiss Modernist Grid  
Type "python test_design_movements.py test 2"
Enter
Sleep 4s

Type "echo 'Test 2 Complete - Swiss Modernist Grid'"
Enter
Sleep 1s

# Run Test 3: Dada Collage
Type "python test_design_movements.py test 3"
Enter
Sleep 4s

Type "echo 'Test 3 Complete - Dada Collage'"
Enter
Sleep 1s

# Run Test 5: Raygun Magazine (skip 4 for time)
Type "python test_design_movements.py test 5"
Enter
Sleep 4s

Type "echo 'Test 5 Complete - Raygun Magazine Style'"
Enter
Sleep 1s

# Run Test 10: Digital Brutalism
Type "python test_design_movements.py test 10"
Enter
Sleep 4s

Type "echo 'Test 10 Complete - Digital Brutalism'"
Enter
Sleep 1s

# Show the generated outputs
Type "ls -la outputs/ | grep -E '\\.(txt|png)$'"
Enter
Sleep 2s

# Show file count
Type "echo 'Generated files:'; ls outputs/ | wc -l"
Enter
Sleep 1s

# Final message
Type "echo 'WibWob Draw: 150+ years of design history in ASCII art!'"
Enter
Sleep 2s