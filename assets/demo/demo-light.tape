# Records the tool on the demo folder. Run from the repository root: vhs assets/demo/demo-light.tape
Output assets/demo/demo-light.gif
Set Shell "bash"
Set FontSize 16
Set Width 1100
Set Height 640
Set Padding 20
Set Theme "Github"
Set TypingSpeed 45ms
Env PS1 "$ "
Hide
Type "clear" Enter
Show
Type "python3 src/contextizer.py examples/demo-project | head -24" Sleep 500ms Enter
Sleep 4s
Type "python3 src/contextizer.py examples/demo-project | wc -lc" Sleep 500ms Enter
Sleep 3s
