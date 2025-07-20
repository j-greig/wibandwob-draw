# VHS Tape: Dada Collage
# Anti-rational chaos and chance operations

Set FontSize 14
Set Width 1200
Set Height 800
Set Theme "One Dark"
Set Padding 20

Output "outputs/test3_dada_collage.gif"

# Navigate and run test
Type "cd ../test_advanced"
Enter
Sleep 500ms

Type "python test_design_movements.py test 3"
Enter
Sleep 4s

# Show completion
Type "echo 'Completed: Dada Collage'"
Enter
Sleep 1s

# Preview output files
Type "ls -la outputs/ | tail -2"
Enter
Sleep 2s