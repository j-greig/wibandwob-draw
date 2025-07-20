# VHS Tape: Swiss Modernist Grid
# Mathematical precision and clean typography

Set FontSize 14
Set Width 1200
Set Height 800
Set Theme "OneDark"
Set Padding 20

Output "outputs/test2_swiss_modernist.gif"

# Navigate and run test
Type "cd ../test_advanced"
Enter
Sleep 500ms

Type "python test_design_movements.py test 2"
Enter
Sleep 4s

# Show completion
Type "echo 'Completed: Swiss Modernist Grid'"
Enter
Sleep 1s

# Preview output files
Type "ls -la outputs/ | tail -2"
Enter
Sleep 2s