Python 3.13.4 (tags/v3.13.4:8a526ec, Jun  3 2025, 17:46:04) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#string Methods
#len()
a="manikanta"
len(a)
9
b="mani kanta"
len(b)
10
c=""
len(c)
0
d=" "
len(d)
1
#count
#it should be called with variable only variable.count
a="twinkle twinkle little star"
a.count("twinkle")
2
a.count("t")
5
a.count("c")
0
a.count(" ")
3
#find a string
a="python"
a[1]
'y'
a.find("n")
5
b="codegnan"
b.find("n")
5
b[5]+b[7]
'nn'
#escape sequences
#\n=new line
#\t=tab space
a="name\nmobileno\tmailid\ncity"
print(a)
name
mobileno	mailid
city
a="name:munna\nmobileno:9866989724\tmailid:tagore.munna27@gmail.com\ncity:vij"
print(a)
name:munna
mobileno:9866989724	mailid:tagore.munna27@gmail.com
city:vij
#replace
a="wait until you succeed"
a.replace("wait","work")
'work until you succeed'
b="wait wait until you succeed"
b.replace("wait","work")
'work work until you succeed'
b.replace("wait","work",1)
'work wait until you succeed'
#upper
a="hello"
a.upper()
'HELLO'
#lower
b="HI"
b.lower()
'hi'
c="python"
c.captalize()
Traceback (most recent call last):
  File "<pyshell#44>", line 1, in <module>
    c.captalize()
AttributeError: 'str' object has no attribute 'captalize'. Did you mean: 'capitalize'?
c.capitalize()
'Python'
d="python course"
d.title()
'Python Course'
e="i am in the class"
e.title()
'I Am In The Class'
#conditions in upper and lower
a="code"
a.islower()
True
a.isupper()
False
a.startwith("c")
Traceback (most recent call last):
  File "<pyshell#54>", line 1, in <module>
    a.startwith("c")
AttributeError: 'str' object has no attribute 'startwith'. Did you mean: 'startswith'?
a.startswith("c")
True
a.endswith("e")
True
b="python course"
b.isalpha()
False
b.isdigit()
False
c=4567
d="1234567"
d.disdigit()
Traceback (most recent call last):
  File "<pyshell#62>", line 1, in <module>
    d.disdigit()
AttributeError: 'str' object has no attribute 'disdigit'. Did you mean: 'isdigit'?
d.isdigit
<built-in method isdigit of str object at 0x000001CD1C0A4D80>
d.isdigit()
True
d.isalnum()
True
e="munna@27"
e.isalnum()
False
#strip()
#lstrip(),rstrip()
a="       munna        "
a.strip()
'munna'
a.lstrip()
'munna        '
a.rstrip()
'       munna'
#split()
a="python java c c++"
a.split()
['python', 'java', 'c', 'c++']
b="i am learning python course"
b.split()
['i', 'am', 'learning', 'python', 'course']
#join()
a="python","java","c","c++"
"".join(a)
'pythonjavacc++'
" ".join(a)
'python java c c++'
"k".join(a)
'pythonkjavakckc++'
#concatenation
a="code"
b="gnan"
print(a+b)
codegnan
print(a+" "+b)
code gnan
fname="mani"
lname="y"
print(fname+lname)
maniy
print(fname+" "+lname)
mani y
print(fname.title()+" "+lname.title())
Mani Y
print((fname+" "+lname)).title()
mani y
Traceback (most recent call last):
  File "<pyshell#94>", line 1, in <module>
    print((fname+" "+lname)).title()
AttributeError: 'NoneType' object has no attribute 'title'
AttributeError: 'NoneType' object has no attribute 'title'
SyntaxError: invalid syntax
a=3
b=6
print(a+b)
9
print("the sume is ",a+b)
the sume is  9
city="vij"
print("the city is ",city)
the city is  vij
name="munna"
print("the name is ",name.upper())
the name is  MUNNA
#format method
a="motu"
b="patlu"
print("hello {}{}".format(a,b))
hello motupatlu
print("hello {} {}".format(a,b))
hello motu patlu
print("hello {} hello {}".format(a,b))
hello motu hello patlu
#fstring
a="sita"
b="rama"
print(f"hello {a}{b}")
hello sitarama
print(f"hello {a} {b}")
hello sita rama
print(f"hello {a} hello {b}")
hello sita hello rama
#list[]
a=[3,5.6,"python",6+9j,True,False]
a
[3, 5.6, 'python', (6+9j), True, False]
type(a)
<class 'list'>
b=[9]
type(c)
<class 'int'>
#append
a=["python","ds","ml","ai"]
a.append("c")
a
['python', 'ds', 'ml', 'ai', 'c']
a.append(["c++","java"])
a
['python', 'ds', 'ml', 'ai', 'c', ['c++', 'java']]
#extend
a=["html","css"]
a.extend(["python","java"])
a
['html', 'css', 'python', 'java']
#insert()
a
['html', 'css', 'python', 'java']
a.insert(1,"ds")
a
['html', 'ds', 'css', 'python', 'java']
a.insert(4,"go")
a
['html', 'ds', 'css', 'python', 'go', 'java']
a=["apple","banana","grapes","mango"]
a.index("grapes")
2
a.copy()
['apple', 'banana', 'grapes', 'mango']
n=a.copy()
n
['apple', 'banana', 'grapes', 'mango']
a.clear()
a
[]
>>> b=[]
>>> a.append("c")
>>> b
[]
>>> #pop()
>>> a=["hi","hello","how","are","you"]
>>> a.pop()
'you'
>>> a
['hi', 'hello', 'how', 'are']
>>> a.pop(3)
'are'
>>> a=["java","c","ml","ai","ds"]
>>> a.sort()
>>> a
['ai', 'c', 'ds', 'java', 'ml']
>>> b=[9,3,0,2,6,8,9,11]
>>> b.sort()
>>> b
[0, 2, 3, 6, 8, 9, 9, 11]
>>> #reverse()
>>> a=["white","black","red"]
>>> a.reverse()
>>> a
['red', 'black', 'white']
>>> b=[7,8,5,4,3,2,0,1]
>>> b.reverse()
>>> b
[1, 0, 2, 3, 4, 5, 8, 7]
>>> a=["html","css","js"]
>>> a.remove("js")
>>> a
['html', 'css']
>>> #len
>>> a=["mango","kiwi","dragon"]
>>> len(a)
3
>>> b="mango"
>>> len(b)
5
