# Assignment 1 Reflection

Installing Python and setting up Visual Studio Code was pretty straightforward. I downloaded Python, installed VS Code, and added the Python extension. After selecting the interpreter, I could write my program and run it right from the built-in terminal, which made testing quick.

Python feels different from Java, C#, and Go mostly because there's less to write before something works. I didn't have to declare variable types or set up a class just to run a simple program. It also uses indentation instead of curly braces, so keeping the code lined up actually matters. The other languages are stricter, which takes more effort but can catch mistakes earlier.

For input and output, I learned that `input()` always returns text, even if the user types a number. I had to convert values using `float()` or `int()` before doing any math. I also learned that f-strings make output much cleaner, especially for lining up dollar amounts and showing two decimal places.

My main challenge was handling bad input. Without any checks, typing a word where a number belonged would crash the program. I fixed this by using a loop with `try` and `except`, so the program asks again until it gets a valid value. I also used an `if/else` statement to reject negative numbers.

So far, I like how readable Python is and how fast I can turn an idea into a working program. What I don't love is that some errors only show up when that part of the code runs, so I have to test different inputs carefully. Overall, it's been an enjoyable language to work with, and building a budget calculator made the basics feel more practical.
