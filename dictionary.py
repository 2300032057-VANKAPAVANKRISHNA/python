Python 3.13.1 (tags/v3.13.1:0671451, Dec  3 2024, 19:06:28) [MSC v.1942 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
student = {"Name":"pavan","age":"20"}
print(student{"Name"})
SyntaxError: invalid syntax. Perhaps you forgot a comma?
print(student["Name"])
pavan
print(student["age"])
20
student=["25"]
print(student["age"])
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    print(student["age"])
TypeError: list indices must be integers or slices, not str
print(student)
['25']
student={"Name":"pavan","age":"20"}
print(student)
{'Name': 'pavan', 'age': '20'}
student["age"]=25
print(student)
{'Name': 'pavan', 'age': 25}
student["Name"]=krishna
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    student["Name"]=krishna
NameError: name 'krishna' is not defined
student["Name"]="krishna"
print(student)
{'Name': 'krishna', 'age': 25}
student["job"]="Ai_engineering"
print(student)
{'Name': 'krishna', 'age': 25, 'job': 'Ai_engineering'}
del student=["age"]
SyntaxError: invalid syntax
del student["age"]
print(student)
{'Name': 'krishna', 'job': 'Ai_engineering'}

print(len(student))
2
print(min(student))
Name
print
<built-in function print>
print(max(student))
job
print(sorted(student))'
SyntaxError: unterminated string literal (detected at line 1)
print(sorted(student))
['Name', 'job']
print(any(student))
True
print(all(student))
True

>>> a={}
>>> print(any(a))
False
>>> 
>>> s={"name":"pavan krishna","age":"20"}
>>> print(s.get("name"))
pavan krishna
>>> print(s.keys())
dict_keys(['name', 'age'])
>>> print(s.values())
dict_values(['pavan krishna', '20'])
>>> print(s.items())
dict_items([('name', 'pavan krishna'), ('age', '20')])
>>> print(s.copy())
{'name': 'pavan krishna', 'age': '20'}
>>> print(s.pop("age"))
20
>>> print(s.values())
dict_values(['pavan krishna'])
>>> print(s.clear())
None
>>> 
>>> 
>>> s={"Name":"pavan","age":"23"}
>>> print(s.popitem())
('age', '23')
>>> print(s)
{'Name': 'pavan'}
>>> print(s.update({"Name":"vanka"}))
None
>>> s.update({"Name":"vanka"})
>>> print(student)
{'Name': 'krishna', 'job': 'Ai_engineering'}
>>> 
>>> 
>>> 
>>> 
>>> 
>>> student={
...     "s1" : {"name":"krishna","age":"60"},
...     "s2" : {"name":"Radha","age":"59"}
...     }
>>> print(student["s1"]["age"])
60
>>> print(student["s2"]["name"])
Radha
