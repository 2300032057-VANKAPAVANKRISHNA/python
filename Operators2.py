Python 3.13.1 (tags/v3.13.1:0671451, Dec  3 2024, 19:06:28) [MSC v.1942 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
name=("Akash")
age=("20")
marks=("55")
print("my name is ",name "age is",age "and my marks are",marks)
SyntaxError: invalid syntax
print("my name is ",name, "age is",age, "and my marks are",marks)
my name is  Akash age is 20 and my marks are 55
name=("Akash")
age=("20")
marks=("55")
SyntaxError: multiple statements found while compiling a single statement
print("my name is:",name, "age is: ",age, "and my marks are: ",marks)
my name is: Akash age is:  20 and my marks are:  55



print("17","12","2026"sep='-')
SyntaxError: invalid syntax. Perhaps you forgot a comma?

print("17","12","2026",sep='-')
17-12-2026

print("17","12","2026",sep='/')
17/12/2026

print("ravi","sita",end="")
ravi sita

print("ravisita",end="@")
ravisita@


print("hello",end="")
hello
print("hello",end="-","world",end='-',"welcome",end="")
SyntaxError: positional argument follows keyword argument
print("hello",end="-","world",end='-',"welcome")
SyntaxError: positional argument follows keyword argument


print("vanka\tkrishna")
vanka	krishna


print("vanka\tpavan\tkrishna")
vanka	pavan	krishna


//f-string
SyntaxError: invalid syntax
>>> ##f-string
>>> 
>>> name="pavan"
>>> age="20"
>>> marks="100"
>>> 
>>> print(f"My name is {name},age is {age},and marks are{marks})
...       
SyntaxError: unterminated f-string literal (detected at line 1)
>>> print(f"My name is {name}age is {age} and marks are{marks})
...       
SyntaxError: unterminated f-string literal (detected at line 1)
>>> print(f"my name is {name}and age is {age} years old")
...       
my name is pavanand age is 20 years old
>>> print(f"My name is {name},age is {age},and marks are{marks})
...       
SyntaxError: unterminated f-string literal (detected at line 1)
>>> 
>>> 
>>> print(f"My name is {name},age is {age},and marks are{marks}")
...       
My name is pavan,age is 20,and marks are100
>>> 
>>> 
>>> name=input("enter the name")
...       
enter the name  pavan
>>> 
>>> name = input("enter the name") age=int(input("enter the age"))
...       
SyntaxError: invalid syntax
>>> 
>>> name = input("enter the name"age=int(input("enter the age")))
...       
SyntaxError: invalid syntax. Perhaps you forgot a comma?
>>> name = input(("enter the name") age=int(input("enter the age")))
...       
SyntaxError: invalid syntax. Perhaps you forgot a comma?
>>> name = input(("enter the name"), age=int(input("enter the age")))
...       
enter the age20
Traceback (most recent call last):
  File "<pyshell#55>", line 1, in <module>
    name = input(("enter the name"), age=int(input("enter the age")))
TypeError: input() takes no keyword arguments
