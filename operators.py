Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#operators
#arthematic
a=2
b=4
print(a+b)
6
print(a-b)
-2
print(a*b)
8
print(a//b)
0
print(a/b)
0.5
print(a**b)
16
print(a%b)
2
#assignment
a=3
b=5
print(a=+b)
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    print(a=+b)
TypeError: print() got an unexpected keyword argument 'a'
a+=b
a
8
a-=2
a
6
b+=a
b
11
a=3
b=5
a-=b
a
-2
a*=b
a
-10
a//=b
a
-2
a/=b
a
-0.4
a**=b
a
-0.010240000000000003
a%=b
a
4.98976
a=3
b=5
a+=b
b
5
a-=b
b
5
a*=b
b
5
a//=b
b
5
a/=b
b
5
a**=b
b
5
a%=b
b
5
5
5
a=3
a=3
b=5
a+=b
a
8
a-=2
a
6
a**=4
a
1296
#comparision
a=4
b=8
a<b
True
b>a
True
a>b
False
B<a
Traceback (most recent call last):
  File "<pyshell#67>", line 1, in <module>
    B<a
NameError: name 'B' is not defined. Did you mean: 'b'?
b<a
False
a!=b
True
a==b
False
a=8
b=8
a==b
True
#Logical
a=5
b=7
a<b and b>a
True
a<=b and b>=a
True
a!=b and a==b
False
a<b or b>a
True
a>=b or a<=b
True
a!=b or a==b
True
not True
False
not False
True
#identify
a=4
type(a) is int
True
type(a) is not int
False
a=5.6
type(a) is float
True
type(a) is not float
False
name="likitha"
type(name) is str
True
type(name) is not str
False
a=5+6j
type(a) is complex
True
type(a) is not complex
False
a=True
type(a) is bool
True
type(a) is not bool
False
a=False
type(a) is bool
True
type(a) is not bool
False
#membership
a=3,4,5,6,7,8,9,10
8 in a
True
20 in a
False
20 not in 1
Traceback (most recent call last):
  File "<pyshell#108>", line 1, in <module>
    20 not in 1
TypeError: argument of type 'int' is not a container or iterable
20 not in a
True
#bitwise
a=2
b=4
a&b
0
a=5
b=7
a&b
5
bin(2)
'0b10'
bin(4)
'0b100'
bin(5)
'0b101'
bin(7)
'0b111'
a=3
b=5
a|b
7
a=4
b=8
a|b
12
a=2
-(a+1)
-3
~a
-3
a=5
~a
-6
a=9
~a
-10
b=-11
~b
10
c=-15

~c
14
a=6
>>> b=9
>>> a^b
15
>>> a=5
>>> b=7
>>> a^b
2
>>> a=3
>>> a<<2
12
>>> bin(3)
'0b11'
>>> a>>3
0
>>> a=5
>>> bin(5)
'0b101'
>>> a>>3
0
>>> a=5
>>> a>>3
0
>>> a<<3
40
>>> a=3
>>> a>>2
0
>>> b=5
>>> b>>2
1
>>> c=3
>>> c>>2
0
>>> a=4
>>> a>>2
1
>>> a=9
>>> a>>3
1
