def get_response(user_input):
    user_input = user_input.lower()

    # Greetings
    if user_input in ["hi", "hello", "hey"]:
        return """
Hello! 👋

I am a git Rule-Based Chatbot.

You can ask me about:
• Variables
• Data Types
• Operators
• Loops
• Functions
• Lists
• Dictionaries
• OOP
• Exception Handling
• File Handling
"""

    # Python
    elif "what is python" in user_input:

        return """
Python is a high-level, interpreted, and object-oriented programming language.

Features:
✔ Easy to learn
✔ Simple syntax
✔ Platform independent
✔ Large community support
✔ Used in AI, Machine Learning, Web Development, Automation, Data Science

Example:

print("Hello World")

Output:
Hello World
"""

    # Variables
    elif "variable" in user_input:

        return """
VARIABLES IN PYTHON

Variables are used to store data values.

Example:

name = "Rishabh"
age = 20
cgpa = 8.5

Here:
name → String
age → Integer
cgpa → Float

Python automatically determines the data type.
No need to declare datatype explicitly.
"""

    # Data Types
    elif "data type" in user_input:

        return """
PYTHON DATA TYPES

1. int
   x = 10

2. float
   y = 3.14

3. str
   name = "Rishabh"

4. bool
   is_student = True

5. list
   nums = [1,2,3]

6. tuple
   data = (1,2,3)

7. dict
   student = {"name":"Rishabh"}

Data types define what kind of value a variable can store.
"""

    # Operators
    elif "operator" in user_input:

        return """
OPERATORS IN PYTHON

Arithmetic Operators:
+  Addition
-  Subtraction
*  Multiplication
/  Division
%  Modulus

Example:

a = 10
b = 5

print(a+b)

Output:
15

Comparison Operators:
==
!=
>
<
>=
<=

Logical Operators:
and
or
not
"""

    # If Else
    elif "if else" in user_input:

        return """
IF-ELSE STATEMENT

Used for decision making.

Syntax:

if condition:
    statement

else:
    statement

Example:

age = 18

if age >= 18:
    print("Adult")
else:
    print("Minor")

Output:
Adult

The program checks the condition.
If True → if block executes.
If False → else block executes.
"""

    # For Loop
    elif "for loop" in user_input:

        return """
FOR LOOP

Used when the number of iterations is known.

Syntax:

for variable in sequence:
    statement

Example:

for i in range(5):
    print(i)

Output:
0
1
2
3
4

Explanation:
range(5) generates values from 0 to 4.
The loop executes 5 times.
"""

    # While Loop
    elif "while loop" in user_input:

        return """
WHILE LOOP

Used when the number of iterations is unknown.

Syntax:

while condition:
    statement

Example:

count = 1

while count <= 5:
    print(count)
    count += 1

Output:
1
2
3
4
5

The loop runs until the condition becomes False.
"""

    # Functions
    elif "function" in user_input:

        return """
FUNCTIONS IN PYTHON

Functions are reusable blocks of code.

Syntax:

def function_name():
    statement

Example:

def greet():
    print("Hello")

greet()

Output:
Hello

Benefits:
✔ Reusability
✔ Cleaner code
✔ Easy debugging
✔ Better modularity
"""

    # Lists
    elif "list" in user_input:

        return """
LISTS IN PYTHON

A list stores multiple values.

Example:

fruits = ["Apple", "Banana", "Mango"]

Accessing elements:

print(fruits[0])

Output:
Apple

Properties:
✔ Ordered
✔ Mutable
✔ Allows duplicate values
"""

    # Dictionary
    elif "dictionary" in user_input:

        return """
DICTIONARY IN PYTHON

Stores data in key-value pairs.

Example:

student = {
    "name":"Rishabh",
    "age":20
}

print(student["name"])

Output:
Rishabh

Properties:
✔ Fast lookup
✔ Mutable
✔ Key-value structure
"""

    # OOP
    elif "oops" in user_input or "oop" in user_input:

        return """
OBJECT ORIENTED PROGRAMMING

OOP is a programming paradigm based on objects.

Main Concepts:

1. Class
   Blueprint of an object

2. Object
   Instance of a class

3. Inheritance
   Reuse properties of another class

4. Polymorphism
   One function, many forms

5. Encapsulation
   Data hiding

6. Abstraction
   Hiding implementation details

Example:

class Student:

    def __init__(self,name):
        self.name = name

s1 = Student("Rishabh")

print(s1.name)

Output:
Rishabh
"""

    # Exception Handling
    elif "exception" in user_input:

        return """
EXCEPTION HANDLING

Used to handle runtime errors.

Example:

try:
    num = 10/0

except ZeroDivisionError:
    print("Cannot divide by zero")

Output:
Cannot divide by zero

Benefits:
✔ Prevents program crash
✔ Handles errors gracefully
"""

    # File Handling
    elif "file handling" in user_input:

        return """
FILE HANDLING

Used to read and write files.

Write Example:

file = open("demo.txt","w")
file.write("Hello")
file.close()

Read Example:

file = open("demo.txt","r")
print(file.read())
file.close()

Modes:
r → Read
w → Write
a → Append
"""

    elif "bye" in user_input:

        return """
Goodbye 👋

Happy Coding!
Keep Practicing Python.
"""

    else:

        return """
I don't know that topic yet.

Try asking:

• What is Python?
• Explain Variables
• Explain Data Types
• Explain Operators
• Explain If Else
• Explain For Loop
• Explain While Loop
• Explain Functions
• Explain Lists
• Explain Dictionary
• Explain OOP
• Explain Exception Handling
• Explain File Handling
"""