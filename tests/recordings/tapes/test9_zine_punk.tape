# VHS Tape: Zine/Punk Aesthetic
# DIY rough edges and anti-establishment

Set FontSize 14
Set Width 1200
Set Height 800
Set Theme "One Dark"
Set Padding 20

Output "outputs/test9_zine_punk.gif"

# Navigate and run test
Type "cd tests/test_advanced"
Enter
Sleep 500ms

Type "python test_design_movements.py test 9"
Enter
Sleep 4s

# Show completion
Type "echo 'Completed: Zine/Punk Aesthetic'"
Enter
Sleep 1s

# Preview output files
Type "ls -la outputs/ | tail -2"
Enter
Sleep 2s