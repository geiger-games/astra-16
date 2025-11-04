# basic programming guide (not BASIC)
the ASTRA-16 has a scripting language :)
i'm just gonna tell you how to code in it.

programs are made in this format:
```
_prg
(insert code)
prg_
```

warning: the following commands need a newline to be processed (so press enter)

typing "save" saves to program buffer.

typing "savefile|(insert filename).prg" saves the program buffer (needs to be saved) into a file.

typing "loadfile|(insert filename).prg" loads a file into the program buffer.

typing "run" runs the program.

put the following commands in a \_prg (insert code) prg\_ block

## echo|...
basically, echo|... lets you print anything. ANYTHING.
for example echo|hello world prints hello world.
echo|$x prints the x variable.
echo|$y prints the y variable.
## loadx|...
loads a number into $x.
## loady|...
loads a number into $y.
## addxy
adds $x and $y, result in $x.
## subxy
subtracts $y from $x, result in $x.
## clear
clears the screen.

fun fact: the astra-16's zapfont has @ (displayed as a lightning bolt, implying zapfont) for any program's "ready" status.