Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#DEEP STRIDING
a="MACHINE LEARNING"
a[1:7:2]
'AHN'
a[2:14:3]
'CNLR'
a[3:15:2]
'HN ERI'
a[1:11:4]
'ANE'

#NEGATIVE STRIDING
a="python course"
a[-1:-9:-3]
'eu '
a[-2:-12:-4]
'sch'
a[-3:-13:-2]
'ro ot'
a[-4:-10:-3]
'u '
a[7:3:1]
''
a[::-1]
'esruoc nohtyp'

# STRING METHODS
#LEN ==> COUNT NO.OF LETTERS IN A STRING
a="codegnan"
len(a)
8
b="python course"
len(b)
13
c=""
len(c)
0
d=" "
len(d)
1

#COUNT ==> NO.OF REPEATED CHARACTERS OR WORDS IN A STRING
a="TWINKLE TWINKLE LITTLE STAR"
count(a)
Traceback (most recent call last):
  File "<pyshell#30>", line 1, in <module>
    count(a)
NameError: name 'count' is not defined. Did you mean: 'round'?
a.count("twinkle")
0
a.count("TWINKLE")
2
a.count("T")
5
a.count("L)
        
SyntaxError: unterminated string literal (detected at line 1)
a.count("T")
        
5
a.count("L")
        
4

#FIND A STRING
        
a="code"
        
a.find("c")
        
0
a.find("e")
        
3
b="codegnan" #considers the first repeated letter
        
b.find("n")
        
5


# ESCAPE SEQUENCES
        
# \N ==> NEW LINE
        
# \T ==> TAB SPACE 1\t== 4 or 8 char
        
a="NAME: HANI\nPHONE:9876543210\tEMAIL: HANI@GMAIL.COM\nCITY: AKIVIDU"
        
print(a)
        
NAME: HANI
PHONE:9876543210	EMAIL: HANI@GMAIL.COM
CITY: AKIVIDU

# REPLACE
        
a="WAIT UNTIL YOU SUCCEED"
        
a.replace("wait","work")
        
'WAIT UNTIL YOU SUCCEED'

# UPPER
        
a="hello"
        
a.upper()
        
'HELLO'
b="HI"
        
b.lower()
        
'hi'

# CAPTILISE
        
a="python"
        
a.capitalize()
        
'Python'
# title b="i am in class"
        
b="i am in class"
        
b.title()
        
'I Am In Class'

a="python"
        
a.startswith("p")
        
True
a.endswith("n")
        
True
a.isupper()
        
False
a.islower()
        
True
a.isdigit()
        
False

a="hello world"
        
a.isalpha()
        
False
b="helloworld"
        
b.isalpha()
        
True
c="Hani12345"
        
c.isalnum()
        
True

#strip is used to remove widespaces
        
a="     Hani     "
        
a.lstrip()
        
'Hani     '
a.rstrip()
        
'     Hani'
a.strip()
        
'Hani'

a="python c java c++"
        
a.split()
...         
['python', 'c', 'java', 'c++']
>>> b="i am in class"
...         
>>> b.split()
...         
['i', 'am', 'in', 'class']
>>> 
>>> a="python","java","c","c++"
...         
>>> "".join(a)
...         
'pythonjavacc++'
>>> " ".join(a)
...         
'python java c c++'
>>> 
>>> a="code"
...         
>>> b="gnan"
...         
>>> print(a+b)
...         
codegnan
>>> print(a+" "+b)
...         
code gnan
>>> fname="hani"
...         
>>> lname="r"
...         
>>> print(fname+lname)
...         
hanir
>>> print(fname.title()+lname.title())
...         
HaniR
>>> print((fname+lname).title())
...         
Hanir
>>> print((fname+" "+lname).title())
...         
Hani R
>>> print((a+" "+b).title())
...         
Code Gnan
