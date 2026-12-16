9:25 PM
11-Dec-26
https://www.youtube.com/watch?v=OvKCESUCWII

Functions: Action that allows humans to get the computer to do things.
Arguments: Input to a function. Influences it in some way.
Side effects: Output, reaction to the action. Audio/Visual etc.
Bugs: Mistake in a program.

Error type: SyntaxError: Keyboard mistake.
input() - Used for user input
Return Values: Get user's input and get it back to the user.
Variables: Container for some value inside of a computer.
'=' is an assignment operator (right to left)

Comments = # Note to yourself
Multi-line
"""
Comment here
"""

Pseudocode: Express your thoughts to outline your program in advance. Structuring your todo list so to speak. 

30:49

13-Dec-26
7:34 PM
docs.python.org/library/functions.html#print
print(*objects, sep=' ', end='\n', file=sys.stdout, flush=False) 
Parameters = Inputs passed to a function
What you can pass = Parameters
Passed Values = Arguments

*objects = any number of objects
sep = Spaces between multiple arguments
end = 
\n = new line

Most used way of giving arguments in str =
print (f"Hello, {name}")

What if user wanted to print a quotation mark?
->Escape Character
print ("Hello, \"friend\"")


docs.python.org/3/library/stdtypes.html#string-methods

int = whole number

interactive mode = write python in terminal, answers right away

float = floating point value, number with a decimal

docs.python.org/3/library/functions.html#round

round(number [, ndigits])
[] = Optional
[, ndigits] = decimal point

For better formatting of numbers, you could code something like:
print(f"{z:,}")
This would give a formatted answer
Example: 1,000
no upper bound for int, floating does have a bound

def = your own functions

def hello(name="Asad"):
    print(f"Hello, {name}")

The typed value after name= will only work as a default value, if there is nothing passed from where the function is called.

in case of no main function, def functions need to be at the top.

def main(): Needs a call "main()" as well

scope = variable only exists in defined context, not outside of that boundary

return = return explicitly
