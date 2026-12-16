**Indoor Voice**

WRITING IN ALL CAPS IS LIKE YELLING.

Best to use your “indoor voice” sometimes, writing entirely in lowercase.

In a file called indoor.py, implement a program in Python that prompts the user for input and then outputs that same input in lowercase. Punctuation and whitespace should be outputted unchanged. You’re welcome, but not required, to prompt the user explicitly, as by passing a str of your own as an argument to input.

Before You Begin

Execute cd by itself in your terminal window. You should find that your terminal window’s prompt resembles the below:

$

Next execute

mkdir indoor

to make a folder called indoor in your codespace.

Then execute

cd indoor

to change directories into that folder. You should now see your terminal prompt as indoor/ $. You can now execute

code indoor.py

to make a file called indoor.py where you’ll write your program.

How to Test

Here’s how to test your code manually. At the indoor/ $ prompt in your terminal: :

    Run your program with python indoor.py. Type HELLO and press Enter. Your program should output hello.
    Run your program with python indoor.py. Type THIS IS CS50 and press Enter. Your program should output this is cs50.
    Run your program with python indoor.py. Type 50 and press Enter. Your program should output 50.

If you run into an error saying your file cannot be opened, retrace your steps to be sure that you are inside your indoor folder and have saved your indoor.py file there. Remember how?

You can execute the below to check your code using check50, a program that CS50 will use to test your code when you submit. But be sure to test it yourself as well!

check50 cs50/problems/2022/python/indoor

Green smilies mean your program has passed a test! Red frownies will indicate your program output something unexpected. Visit the URL that check50 outputs to see the input check50 handed to your program, what output it expected, and what output your program actually gave.
How to Submit

In your terminal, execute the below to submit your work.

submit50 cs50/problems/2022/python/indoor

**Playback Speed**

Some people have a habit of lecturing speaking rather quickly, and it’d be nice to slow them down, a la YouTube’s 0.75 playback speed, or even by having them pause between words.

In a file called playback.py, implement a program in Python that prompts the user for input and then outputs that same input, replacing each space with ... (i.e., three periods).

Before You Begin

Log into cs50.dev, click on your terminal window, and execute cd by itself. You should find that your terminal window’s prompt resembles the below:

$

Next execute

mkdir playback

to make a folder called playback in your codespace.

Then execute

cd playback

to change directories into that folder. You should now see your terminal prompt as playback/ $. You can now execute

code playback.py

to make a file called playback.py where you’ll write your program.
How to Test

Here’s how to test your code manually:

    Run your program with python playback.py. Type This is CS50 and press Enter. Your program should output:

    This...is...CS50    

    Run your program with python playback.py. Type This is our week on functions and press Enter. Your program should output:

    This...is...our...week...on...functions

    Run your program with python playback.py. Type Let's implement a function called hello and press Enter. Your program should output

    Let's...implement...a...function...called...hello

You can execute the below to check your code using check50, a program that CS50 will use to test your code when you submit. But be sure to test it yourself as well!

check50 cs50/problems/2022/python/playback

Green smilies mean your program has passed a test! Red frownies will indicate your program output something unexpected. Visit the URL that check50 outputs to see the input check50 handed to your program, what output it expected, and what output your program actually gave.
How to Submit

In your terminal, execute the below to submit your work.

submit50 cs50/problems/2022/python/playback

**Making Faces**

Before there were emoji, there were emoticons, whereby text like :) was a happy face and text like :( was a sad face. Nowadays, programs tend to convert emoticons to emoji automatically!

In a file called faces.py, implement a function called convert that accepts a str as input and returns that same input with any :) converted to 🙂 (otherwise known as a slightly smiling face) and any :( converted to 🙁 (otherwise known as a slightly frowning face). All other text should be returned unchanged.

Then, in that same file, implement a function called main that prompts the user for input, calls convert on that input, and prints the result. You’re welcome, but not required, to prompt the user explicitly, as by passing a str of your own as an argument to input. Be sure to call main at the bottom of your file.

Before You Begin

Execute cd by itself in your terminal window. You should find that your terminal window’s prompt resembles the below:

$

Next execute

mkdir faces

to make a folder called faces in your codespace.

Then execute

cd faces

to change directories into that folder. You should now see your terminal prompt as faces/ $. You can now execute

code faces.py

to make a file called faces.py where you’ll write your program.

How to Test

Here’s how to test your code manually:

    Run your program with python faces.py. Type Hello :) and press Enter. Your program should output:

    Hello 🙂

    Run your program with python faces.py. Type Goodbye :( and press Enter. Your program should output:

    Goodbye 🙁

    Run your program with python faces.py. Type Hello :) Goodbye :( and press Enter. Your program should output

    Hello 🙂 Goodbye 🙁

You can execute the below to check your code using check50, a program that CS50 will use to test your code when you submit. But be sure to test it yourself as well!

check50 cs50/problems/2022/python/faces

Green smilies mean your program has passed a test! Red frownies will indicate your program output something unexpected. Visit the URL that check50 outputs to see the input check50 handed to your program, what output it expected, and what output your program actually gave.
How to Submit

In your terminal, execute the below to submit your work.

submit50 cs50/problems/2022/python/faces

**Einstein**

Even if you haven’t studied physics (recently or ever!), you might have heard that 𝐸 =𝑚⁢𝑐2
, wherein 𝐸
represents energy (measured in Joules), 𝑚
represents mass (measured in kilograms), and 𝑐
represents the speed of light (measured approximately as 300000000 meters per second), per Albert Einstein et al. Essentially, the formula means that mass and energy are equivalent.

In a file called einstein.py, implement a program in Python that prompts the user for mass as an integer (in kilograms) and then outputs the equivalent number of Joules as an integer. Assume that the user will input an integer.

Before You Begin

Log into cs50.dev, click on your terminal window, and execute cd by itself. You should find that your terminal window’s prompt resembles the below:

$

Next execute

mkdir einstein

to make a folder called einstein in your codespace.

Then execute

cd einstein

to change directories into that folder. You should now see your terminal prompt as einstein/ $. You can now execute

code einstein.py

to make a file called einstein.py where you’ll write your program.
How to Test

Here’s how to test your code manually:

    Run your program with python einstein.py. Type 1 and press Enter. Your program should output:

    90000000000000000

    Run your program with python einstein.py. Type 14 and press Enter. Your program should output:

    1260000000000000000

    Run your program with python einstein.py. Type 50 and press Enter. Your program should output

    4500000000000000000

You can execute the below to check your code using check50, a program that CS50 will use to test your code when you submit. But be sure to test it yourself as well!

check50 cs50/problems/2022/python/einstein

Green smilies mean your program has passed a test! Red frownies will indicate your program output something unexpected. Visit the URL that check50 outputs to see the input check50 handed to your program, what output it expected, and what output your program actually gave.
How to Submit

In your terminal, execute the below to submit your work.

submit50 cs50/problems/2022/python/einstein

**Tip Calculator**

    And now for my Wizard tip calculator.

    — Morty Seinfeld

In the United States, it’s customary to leave a tip for your server after dining in a restaurant, typically an amount equal to 15% or more of your meal’s cost. Not to worry, though, we’ve written a tip calculator for you, below!

def main():
    dollars = dollars_to_float(input("How much was the meal? "))
    percent = percent_to_float(input("What percentage would you like to tip? "))
    tip = dollars * percent
    print(f"Leave ${tip:.2f}")


def dollars_to_float(d):
    # TODO


def percent_to_float(p):
    # TODO


main()

Well, we’ve written most of a tip calculator for you. Unfortunately, we didn’t have time to implement two functions:

    dollars_to_float, which should accept a str as input (formatted as $##.##, wherein each # is a decimal digit), remove the leading $, and return the amount as a float. For instance, given $50.00 as input, it should return 50.0.
    percent_to_float, which should accept a str as input (formatted as ##%, wherein each # is a decimal digit), remove the trailing %, and return the percentage as a float. For instance, given 15% as input, it should return 0.15.

Assume that the user will input values in the expected formats.
Hints

Before You Begin

Log into cs50.dev, click on your terminal window, and execute cd by itself. You should find that your terminal window’s prompt resembles the below:

$

Next execute

mkdir tip

to make a folder called tip in your codespace.

Then execute

cd tip

to change directories into that folder. You should now see your terminal prompt as tip/ $. You can now execute

code tip.py

to make a file called tip.py. Copy and paste the code above into a file, and complete the implementations of dollars_to_float and percent_to_float, replacing each TODO with one or more lines of your own code.
How to Test

Here’s how to test your code manually:

    Run your program with python tip.py. Type $50.00 and press Enter. Then, type 15% and press Enter. Your program should output:

    Leave $7.50    

    Run your program with python tip.py. Type $100.00 and press Enter. Then, type 18% and press Enter. Your program should output:

    Leave $18.00

    Run your program with python tip.py. Type $15.00 and press Enter. Then, type 25% and press Enter. Your program should output

    Leave $3.75

You can execute the below to check your code using check50, a program that CS50 will use to test your code when you submit. But be sure to test it yourself as well!

check50 cs50/problems/2022/python/tip

Green smilies mean your program has passed a test! Red frownies will indicate your program output something unexpected. Visit the URL that check50 outputs to see the input check50 handed to your program, what output it expected, and what output your program actually gave.
How to Submit

In your terminal, execute the below to submit your work.

submit50 cs50/problems/2022/python/tip
