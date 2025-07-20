# VHS Tape: Bauhaus Constructivism
# Form follows function geometric abstraction

Set FontSize 14
Set Width 1200
Set Height 800
Set Theme "One Dark"
Set Padding 20

Output "outputs/test4_bauhaus.gif"

# Navigate and run test
Type "cd ../test_advanced"
Enter
Sleep 500ms

Type "python test_design_movements.py test 4"
Enter
Sleep 4s

# Show completion
Type "echo 'Completed: Bauhaus Constructivism'"
Enter
Sleep 1s

# Preview output files
Type "ls -la outputs/ | tail -2"
Enter
Sleep 2s