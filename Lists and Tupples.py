Python 3.13.1 (tags/v3.13.1:0671451, Dec  3 2024, 19:06:28) [MSC v.1942 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
a=[10,20,30]
b=[30,40,50]
print(a+b)
[10, 20, 30, 30, 40, 50]
print(a*3)
[10, 20, 30, 10, 20, 30, 10, 20, 30]
print(10 in a)
True
print(70 in b)
False
print(70 not in b)
True
a=[10,20,30,40]
a.append(50)
print(a)
[10, 20, 30, 40, 50]
a.extend([60,70,80])
print(a)
[10, 20, 30, 40, 50, 60, 70, 80]
a.remove(a)
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    a.remove(a)
ValueError: list.remove(x): x not in list
del (30)
SyntaxError: cannot delete literal
a.remove([:3])
SyntaxError: invalid syntax
print(a[0:2])
[10, 20]
a=[100,101,102,103,104,105]
a.insert(6,106)
print(a)
[100, 101, 102, 103, 104, 105, 106]
a.insert(2,102.1)
print(a)
[100, 101, 102.1, 102, 103, 104, 105, 106]
print(a.pop())
106
print(a)
[100, 101, 102.1, 102, 103, 104, 105]
print(a.pop(2))
102.1
print(a)
[100, 101, 102, 103, 104, 105]
a.count(104)
1
a.clear()
print(a)
[]


a=[40,20,10,90]
a.sort()
print(a)
[10, 20, 40, 90]
a.reverse()
print(a)
[90, 40, 20, 10]

a=[10,20,30]
a.copy()
[10, 20, 30]
[10, 20, 30]
[10, 20, 30]

a=[40,90,100]
b=sorted(a)
print(b)
[40, 90, 100]
a.append(20)
print(b)
[40, 90, 100]
a.insert(3,20)
print(b)
[40, 90, 100]
print(a)
[40, 90, 100, 20, 20]
b=sorted(a)
print(b)
[20, 20, 40, 90, 100]



a=[[1,2],[3,4]]
a.index(2)
Traceback (most recent call last):
  File "<pyshell#54>", line 1, in <module>
    a.index(2)
ValueError: 2 is not in list
print(a[0][0])
1
print(a[1][4])
Traceback (most recent call last):
  File "<pyshell#56>", line 1, in <module>
    print(a[1][4])
IndexError: list index out of range
print(a[1][1])
4
print([0][1])
Traceback (most recent call last):
  File "<pyshell#58>", line 1, in <module>
    print([0][1])
IndexError: list index out of range
print(a[0][1])
2
print(a[1][0])
3



s=[10,20,30]
print(30 in s)
True
s1=(10,20,30,40,40)
print(s1)
(10, 20, 30, 40, 40)

s2={10,20,30,40,40}
s3={40,50,100,200,300}
print(a.union(b))
Traceback (most recent call last):
  File "<pyshell#71>", line 1, in <module>
    print(a.union(b))
AttributeError: 'list' object has no attribute 'union'
print(s2.union(s3))
{100, 40, 200, 10, 300, 50, 20, 30}


print(s2.interjection(s2))
Traceback (most recent call last):
  File "<pyshell#75>", line 1, in <module>
    print(s2.interjection(s2))
AttributeError: 'set' object has no attribute 'interjection'. Did you mean: 'intersection'?
print(s2.intersection(s2))
{40, 10, 20, 30}
print(s2.difference(s1))
set()
print(s2.difference(s3))
{10, 20, 30}
print(s3.difference(s2))
{200, 50, 100, 300}

print(s2.symmentric differencd(s2))
SyntaxError: invalid syntax. Perhaps you forgot a comma?
print(s2.symmentric differencd(s3))
SyntaxError: invalid syntax. Perhaps you forgot a comma?
print(s2.symmentric difference(s2))
SyntaxError: invalid syntax. Perhaps you forgot a comma?
print(s2.symmentric_differencd(s2))
Traceback (most recent call last):
  File "<pyshell#84>", line 1, in <module>
    print(s2.symmentric_differencd(s2))
AttributeError: 'set' object has no attribute 'symmentric_differencd'. Did you mean: 'symmetric_difference'?
print(s2.symmentric_difference(s2))
Traceback (most recent call last):
  File "<pyshell#85>", line 1, in <module>
    print(s2.symmentric_difference(s2))
AttributeError: 'set' object has no attribute 'symmentric_difference'. Did you mean: 'symmetric_difference'?
print(s2.symmentric_difference(s3))
Traceback (most recent call last):
  File "<pyshell#86>", line 1, in <module>
    print(s2.symmentric_difference(s3))
AttributeError: 'set' object has no attribute 'symmentric_difference'. Did you mean: 'symmetric_difference'?
print(s3.difference(s2))
{200, 50, 100, 300}
a={10,20,30,40,50}
b={20,30,40}
print(a.issubset(b))
False
print(b.issubset(a))
True
print(a.issuperset(b))
True
print(b.issuperset(a))
False



s={12,13,14,15}
s=add(16)
Traceback (most recent call last):
  File "<pyshell#99>", line 1, in <module>
    s=add(16)
NameError: name 'add' is not defined
s.add(16)
print(s)
{12, 13, 14, 15, 16}
>>> s.update([17,18])
>>> print(s)
{12, 13, 14, 15, 16, 17, 18}
>>> s.pop()
12
>>> s.count()
Traceback (most recent call last):
  File "<pyshell#105>", line 1, in <module>
    s.count()
AttributeError: 'set' object has no attribute 'count'
>>> s.remove(18)
>>> print(S)
Traceback (most recent call last):
  File "<pyshell#107>", line 1, in <module>
    print(S)
NameError: name 'S' is not defined
>>> print(s)
{13, 14, 15, 16, 17}
>>> s.sort()
Traceback (most recent call last):
  File "<pyshell#109>", line 1, in <module>
    s.sort()
AttributeError: 'set' object has no attribute 'sort'
>>> 
>>> s[10,20,30]
Traceback (most recent call last):
  File "<pyshell#111>", line 1, in <module>
    s[10,20,30]
TypeError: 'set' object is not subscriptable
>>> s=[10,20,30]
>>> print(s[0:2])
[10, 20]
>>> s = [10,20,30]
>>> print(s[0:4])
[10, 20, 30]
>>> s.clear()
>>> print(s)
[]
>>> s.discard(30)
Traceback (most recent call last):
  File "<pyshell#118>", line 1, in <module>
    s.discard(30)
AttributeError: 'list' object has no attribute 'discard'
>>> print(s)
[]
