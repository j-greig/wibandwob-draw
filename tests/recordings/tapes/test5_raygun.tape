# VHS Tape: Raygun Magazine
# Deconstructed typography explosion

Set FontSize 14
Set Width 1200
Set Height 800
Set Theme "One Dark"
Set Padding 20

Output "outputs/test5_raygun.gif"

# Navigate and run test
Type "cd ../test_advanced"
Enter
Sleep 500ms

Type "python test_design_movements.py test 5"
Enter
Sleep 4s

# Show completion
Type "echo 'Completed: Raygun Magazine Style'"
Enter
Sleep 1s

# Preview output files
Type "ls -la outputs/ | tail -2"
Enter
Sleep 2s