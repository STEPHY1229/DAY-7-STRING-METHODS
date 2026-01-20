                                               POSITIVE STRIDING
                                               
#highest to lowest not possible

Ex: a="MACHINE LEARNING"
    a[1:7:2]
    'AHN'

                                               NEGATIVE STRIDING

#lowest to highest not possible
a="p    y   t   h   o   n   c   o   u   r  s  e"
  -12 -11 -10  -9  -8  -7  -6  -5  -4  -3 -2  -1

a[-1:-9:-3]
'eu '
a[-2:-12:-4]
'sch'
a[-3:-13:-2]
'ro ot'
a[-4:-10:-3]
'u '

* REVERSE A STRING IS A[::-1]

                                               STRING METHODS

# 1. LEN ==> COUNT NO.OF LETTERS IN A STRING
                                               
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

# 2. COUNT ==> NO.OF REPEATED CHARACTERS OR WORDS IN A STRING

a="TWINKLE TWINKLE LITTLE STAR"
a.count("TWINKLE")
2
a.count("T")
5

# 3. FIND A STRING
        
a="code"        
a.find("c")        
0
a.find("e")        
3
b="codegnan" #considers the first repeated letter        
b.find("n")       
5

# 4. # ESCAPE SEQUENCES
    # \N ==> NEW LINE
    # \T ==> TAB SPACE 1\t== 4 or 8 char
        
a="NAME: HANI\nPHONE:9876543210\tEMAIL: HANI@GMAIL.COM\nCITY: AKIVIDU"        
print(a)        
NAME: HANI
PHONE:9876543210	EMAIL: HANI@GMAIL.COM
CITY: AKIVIDU

# 5. REPLACE
        
a="WAIT UNTIL YOU SUCCEED"       
a.replace("wait","work")        
'WAIT UNTIL YOU SUCCEED'

#6. UPPER
        
a="hello"        
a.upper()       
'HELLO'

# 7. lower
b="HI"       
b.lower()  
'hi

#8. CAPTILISE
a="python"
Python

#9.title
a="i am hani"
I Am Hani

# 10.
a="python"
a.startswith("p")
True

#11.
a.endswith("n")
True

#12.
a.isupper()
False

#13.
a.islower()
True

#14.
a.isdigit()        
False

#15.
a="hello world"
a.isalpha()        
False
b="helloworld"
b.isalpha()
True
c="Hani12345"

#16.
c.isalnum()
True

#17.strip is used to remove widespaces
a="     Hani     "
a.lstrip()       
'Hani     '
a.rstrip()       
'     Hani'
a.strip()
'Hani'

#18.split
"b.split()
['i', 'am', 'in', 'class']

#19.join
a="python","java","c","c++"
"".join(a)
'pythonjavacc++'
" ".join(a)       
'python java c c++'

#20.concatenation
a="code"      
b="gnan"        
print(a+b)      
codegnan
print((a+" "+b).title())#title concatenation
Code Gnan




    
