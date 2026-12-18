Python 3.13.1 (tags/v3.13.1:0671451, Dec  3 2024, 19:06:28) [MSC v.1942 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> first_name = "Vanka"
>>> last_name = "pavan krishna"
>>> print(first_name + "" last_name)
SyntaxError: invalid syntax. Perhaps you forgot a comma?
>>> print(first_name + "" + last_name)
Vankapavan krishna
>>> print(first_name + " " + last_name)
Vanka pavan krishna
>>> 
>>> 
>>> #Repetation
>>> print("pavan" * 5)
pavanpavanpavanpavanpavan
>>> print("pavan " * 5)
pavan pavan pavan pavan pavan 
>>> 
>>> print("pavan "\ * 5)
SyntaxError: unexpected character after line continuation character
>>> SyntaxError: unexpected character after line continuation character
SyntaxError: invalid syntax
>>> 
>>> 
>>> #Sorting
>>> 
>>> text="vanka pavan krishna"
>>> 
>>> print(sorted(text))
[' ', ' ', 'a', 'a', 'a', 'a', 'a', 'h', 'i', 'k', 'k', 'n', 'n', 'n', 'p', 'r', 's', 'v', 'v']
>>> print(sorted(text)return=True)
SyntaxError: invalid syntax
>>> print(sorted(text,reverse=True))
['v', 'v', 's', 'r', 'p', 'n', 'n', 'n', 'k', 'k', 'i', 'h', 'a', 'a', 'a', 'a', 'a', ' ', ' ']
>>> 
>>> 
>>> #Ascii
>>> 
>>> print(chr(A))
Traceback (most recent call last):
  File "<pyshell#27>", line 1, in <module>
    print(chr(A))
NameError: name 'A' is not defined
>>> print(chr('A'))
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    print(chr('A'))
TypeError: 'str' object cannot be interpreted as an integer

print(ord('A'))
65
print(chr(65))
A
print(ord('p k'))
Traceback (most recent call last):
  File "<pyshell#32>", line 1, in <module>
    print(ord('p k'))
TypeError: ord() expected a character, but string of length 3 found
print(ord('P')('K'))
Traceback (most recent call last):
  File "<pyshell#33>", line 1, in <module>
    print(ord('P')('K'))
TypeError: 'int' object is not callable
print(ord('p'))
112
print(ord('k'))
107
print(ord('P'))
80
print(ord('K'))
75
print(ord('H'))
72
print(ord('S'))
83


#Case Conversion

print("pavan",uppper)
Traceback (most recent call last):
  File "<pyshell#44>", line 1, in <module>
    print("pavan",uppper)
NameError: name 'uppper' is not defined
print("pavan".upper)
<built-in method upper of str object at 0x000002D9E678D3E0>
print("pavan".upper())
PAVAN
print("krishna".upper())
KRISHNA

print("ABI".lower())
abi

print("vanka pavan".title())
Vanka Pavan
print("pavankrishna".capitalize())
Pavankrishna
print("PavanKrishna".swap())
Traceback (most recent call last):
  File "<pyshell#53>", line 1, in <module>
    print("PavanKrishna".swap())
AttributeError: 'str' object has no attribute 'swap'
print("PavanKrishna".swapcase())
pAVANkRISHNA



#Casefold
print("ssαλούχιος".casefold())
ssαλούχιοσ
print(" Σαλούχιος".casefold())
 σαλούχιοσ

#Alignment
 

print("Python".center(10,"*"))
**Python**

print("pavan".center(15,"*"))
*****pavan*****

print("Pavan".ljust(7,"_"))
Pavan__
print("Pavan".ljust(12,"_"))
Pavan_______

print("Pavan "Rjust(10,"-"))
SyntaxError: invalid syntax. Perhaps you forgot a comma?
print("Pavan"Rjust(10,"-"))
SyntaxError: invalid syntax. Perhaps you forgot a comma?
print("Pavan "rjust(10,"-"))
SyntaxError: invalid syntax. Perhaps you forgot a comma?
print("Pavan ".rjust(10,"-"))
----Pavan 
print(" Pavan ".rjust(10,"-"))
--- Pavan 


#Search and Find methods

print("hello",find(1))
Traceback (most recent call last):
  File "<pyshell#79>", line 1, in <module>
    print("hello",find(1))
NameError: name 'find' is not defined




pr
Traceback (most recent call last):
  File "<pyshell#81>", line 2, in <module>
    pr
NameError: name 'pr' is not defined
print("hello".find('l'))
2

#slicing(n-1)

text="pavan"
print(text[0:2])
pa
print(text[:2])
pa
print(text[:3])
pav
print(text[1:])
avan

#finding

print("pavankrishna".rfind(h))
Traceback (most recent call last):
  File "<pyshell#94>", line 1, in <module>
    print("pavankrishna".rfind(h))
NameError: name 'h' is not defined
print("pavankrishna".rfind('h'))
9
print("pavankrishna".index('h'))
9
print("pavankrishna".rindex('h'))
9
print("pavankrishna".find('z'))
-1


#string testing methods

print("abi".startswith('a'))
True
print("sandwich".endswith('h'))
True
print("sandwich".endswith('j'))
False
print("hello".isalpha())
True
print("12345".isalnum())
True
print("12345".isalpha())
False
print("1234".isdigit())
True


print("pavan".replace("v,a,n","1")

     print("pavan".replace("v,a,n","1")
           
SyntaxError: '(' was never closed
print("pavan".replace("v,a,n","1"))
           
pavan
print("pavai".replace("i","n"))
           
pavan


text = "Python@123#"
           
a=str.maketrans(" ", " ","@#")
           
r=text.translate(a)
           
print(r)
           
Python123

text="hello@123#"
           
a=str.maketrans("hello","4567","@#")
           
Traceback (most recent call last):
  File "<pyshell#126>", line 1, in <module>
    a=str.maketrans("hello","4567","@#")
ValueError: the first two maketrans arguments must have equal length
a = str.maketrans("helo","4567","@#")
           
r = text.translate(a)
           
print(r)
           
45667123

#whitspace and Trimming
           
print("--------------------pavan",lstrip('-'))
           
Traceback (most recent call last):
  File "<pyshell#132>", line 1, in <module>
    print("--------------------pavan",lstrip('-'))
NameError: name 'lstrip' is not defined
print("--------------------pavan".lstrip('-'))
           
pavan
print("--------------------pavan".rstrip('-'))
           
--------------------pavan
print("pavan-------------".rstrip('-'))
           
pavan

print("hello".encode('utf-8'))
           
b'hello'
print("b'hello".decode('utf-8'))
           
Traceback (most recent call last):
  File "<pyshell#138>", line 1, in <module>
    print("b'hello".decode('utf-8'))
AttributeError: 'str' object has no attribute 'decode'. Did you mean: 'encode'?
print(b'hello'.decode('utf-8'))
           
hello
