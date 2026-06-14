import math


print("its my egoist world")
name = "anshu"
age = 18 
old = False
height = 77.7
age2 = 19

#A variable is a name given to a memory location in a program.

print(name)
print("name")

print(age)
print(age2)
print(height)

print("my name is: " + name)
print("my age is: " + str(age))
print("my height is: " + str(height))

print(type(name))
print(type(age))
print(type(height))
print(type(old))

a = 10
b = 20  
sum = a + b
print("the sum of a and b is:", sum)

#Expression Execution
#String & Numeric values can operate together with*
A,B = 2,3
Txt = "@"
print(2*Txt*B)
print(2*Txt*3)


#String & string can operate with +
C= "2"
print((str(A)+Txt)*B)
print((C+Txt)*B)


#Numeric values can operate with all arithmetic operators
D = 4
print(A+B*D)

#Arithmetic expression with Integer and float will result in float
a = 10
b = 5.0
c = a*b
print(c)

#Result of division operator with two integers will be float
A= 6
B= 3
print(A/B)

#Integer division with float and int will give int displayed as float
A= 1.6
B=3
C= A//B
print(C)
print(A/B)
"""INTEGER DIVISION (//) WORKS SAME AS THAT FLOOR DOES in math module. 
FLOOR gives the closest integer less than or equal to the float value of result """
#result of A//B is same as floor(A/B)
A=12
B=-5
print(A/B)
print(A//B)
print(math.floor(A/B))
#HERE -3 IS SMALLER THAN -2.4, SO FLOOR GIVES -3 AS RESULT OF A//B

A= 12
B=5
print(A//B)
#HERE 2.4 IS SMALLER THAN 3, SO FLOOR GIVES 2 AS RESULT OF A//B

#taking input from user
name = input("enter your name: ")
age = int(input("enter your age: "))
print("your name is: " , name)
print("your age is: " , str(age))
height = float(input("enter your height: "))
print("my name is: " + name, "my age is: " + str(age), "my height is: " + str(height))
print("my name is: " ,name, "my age is: " , age, "my height is: " , height)


#conditional statements
traffic_light = input("light color:")
if (traffic_light == "red"):
    print("stop")
elif (traffic_light == "yellow"):
    print("slow down")
elif (traffic_light=="green"):
    print("go")
else:
    print("light is broken")

marks = int(input("marks:"))
if (marks >=90):
 print("Grade = A+")
elif (marks >=80 and marks <90):
   print("Grade = A")
elif (marks >=70 and marks<80):
 print("Grade = B")
else:
   print("Student = failed")

A = int(input("A:"))
G = input("M/F : ")
if((A == 1 or A == 2) and G == "M"):
 print("fee is 100")
elif(A == 3 or A == 4 or G == "F"):
 print("fee is 200")
elif(A == 5 and G == "M"):
 print("fee is 300")
else:
 print("no fee")
 #check by putting A = 5, G =M and A= 2 , G= F
 
#Single Line If / Ternary Operator

#<var> = <val1> if <condition> else <val2>

food = input("food :")
eat = "Yes" if food == "cake" else "no"
print(eat)
#long method 
food = input("food:")
if (food == "cake"):
  print("eat:", "yes")
else:
  print("eat:","no")

#<stt1> if <condition> else <stt2>
food = input("food : ")
print("sweet") if food == "cake" or food == "jalebi" else print("not sweet")

#Clever If / Ternary Operator
#<var> = (false_val, true_val) [<condition>]
age = int(input("age:"))
#short method
# vote = ("yes", "no") [age < 18] 
#long method 

if (age>= 18):
  vote = "yes"
else: 
  vote = "no"
print(vote)
 

"""Types of Operators
An operator is a symbol that performs a certain operation between operands.
. Arithmetic Operators (+ , - , * , /, % , ** )

. Relational / Comparison Operators ( == , != ,> , <, >= , <= )

· Assignment Operators ( = , +=, -= , *= , /= , %= , **= )

· Logical Operators ( not, and, or )
"""

#arithmatic operator
a= 10
b = 5 
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a%b)#remainder
print(a**b)#a^b 
#relational operator
a = 20
b = 50
print(a==b)#false
print(a!=b)#true
print(a<=b)#true
print(a>b)#false
print(a>=b)#False

#assignment operator 
num = 10
num= num +10
num+=10
#both above two meaning same 
num5= 5*num
num5*=5
#both  above two meaning same
print("num:", num)
print("num5",num5)
num1= 10
#num1 **=2 same as below line
num1 =num1**2
print(num1)

#Logical operator 
#NOT>AND>OR (PRIORITY)
"""X     Y        X and Y       X or Y        NOT(x)

T        T         T             T             F

T        F         F             T             F
 
F        T         F             T             T

F        T         F             F             T"""

a = 10 
b=5
print(not(a>b))
print(a>b)

#type conversion
a = 7
b=int("3")
sum = a+(b)
#print(a+b) error
print(type(b),sum)


x = "abc"
y =  23
print((x)+str(y))
#print(int(x)+y) it wont work,
#cuz jis data ko convert kr rhe hai wo us data type m fit hona chahiye

name: str = input("name:")
age = input("my age:")
marks =input("i got:")
print("name:",type(name),name,"my age:" ,type(age),age ,"my marks:" ,type(marks), marks)
name = input("name:")
age = int(input("my age:"))
marks =float(input("i got:"))
print("name:",type(name),name,"my age:" ,type(age),age ,"my marks:" ,type(marks), marks)


x= int(input("lenght of side of square:"))
#x **=2
#print("area of square:") this also work
print("area of square:",x **2)

a =  float(input("first no:"))
b = float(input("second no:"))
print(" average no :" , (a+b)/2)

a = int(input("first no"))
b = int(input("second no :"))
print(a>=b)

#strings and condition
#escape sequence charcter like /n , /t
str1 = "this is a string. we are creting it for learning python."
str2 = "this is a string.\nwe are creting it for learning python."
str3 = "this is a string.\twe are creting it for learning python."
print(str1)
print(str2)
print(str3)

#concatenation of string
str4 = "hello"
str5 = "world"
print(str4 + str5)
print(str4 + " " + str5)

#len() function to find length of string
len1 = len(str4)
len2 = len(str5)
print("length of str4:", len1)
print("length of str5:", len2)
final_len = len1 + len2
print("length of str4 and str5:", final_len)
final_len2 = len(str4 + str5)
print("length of str4 and str5:", final_len2)
final_str = str4+ " " + str5 #space is also a character, special character also counted in length of string
initial_str = str4 + str5
print(len(initial_str))
print(len(final_str))

#indexing and slicing(accessing part  of string) of string
#str[starting_index:ending_index] starting index is inclusive and ending index is exclusive
str1 = "Anshu kumar"
print(str1[0]) #A
print(str1[6]) #k
print(str1[-1]) #r
print(str1[-4]) #u
print(str1[0:5]) #Anshu
print(str1[6:11]) #kumar
print(str1[:5]) #Anshu
print(str1[6:]) #kumar
print(str1[:]) #Anshu kumar 
print(str1[5]) #space
print(str1[0:]) #it is same as str1n[:] it will print whole string
print(str1[1:])#it is same as print(str1[1:len(str1)])it will print whole string except first character
print(str1[1:len(str1)])

#slicing negative index
print(str1[-5:-1]) #kuma
print(str1[-5:]) #kumar 
print(str1[:-1]) #Anshu kuma
print(str1[-1:]) #r
print(str1[-1:-5]) #it will not print anything because starting index is greater than ending index
print(str1[-5:-1]) #kuma
print(str1[-7:-3]) #u ku

"""String Functions

str = "I am a coder."

str.endswith("er.") #returns true if string ends with substr

str.capitalize() #capitalizes 1st char

str.replace( old, new) #replaces all occurrences of old with new

str.find( word ) #returns 1st index of 1st occurrence

str.count("am") #counts the occurrence of substr in string"""

STR = "i am anshu kumar."
print(STR.endswith("mar."))
print(STR.endswith("kum"))
print(STR.capitalize())
print(STR)
print(STR.replace("anshu", "Anshu"))
print(STR.replace("a", "A"))
print(STR.find("anshu"))
print(STR.find("a"))
print(STR.count("a"))

marks = int(input("enter marks:"))
if (marks >=90):
    grade = "A"
elif (marks >=80 and marks<= 90):
    grade= "B"
elif(marks <=80 and marks>=70):
    grade = "c"
else:
    grade="d"
print("GRADE OF STUDENTS:",grade) 

age = int(input("enter age:"))
if (age >=18):
    x = "can vote"
    if(age>=80):#nesting
        x = "cant vote"
else:
    x = "cant vote"
print("eligibility:", x)

x= int(input("enter a no."))
if (x/2 == x//2):
    y =" even"
else:
    y=" odd "
print("the no . is:", y) 
   
x   = int(input("enter a no."))
if (x%2 ==0):
    y =" even"
else:
    y=" odd "
print("the no . is:", y) 


x = int(input(" enter a no:"))
y = int(input("enter 2nd no:"))   
z =  int(input("enter 3rd no:"))

if (x > y and x> z):
    gno = "x"
elif ( y > x and y>z):
    gno ="y"
else: 
    gno= "z"        
print("greateast no among 3:", gno)
 
x= int(input("enter a no:"))
if(x%7==0):
    print("mul of 7")
else:
    print("not mul") 
   

#list in python
#list is a collection of items which is ordered and changeable. It allows duplicate members.
#list is defined by using square brackets []
#list stores set of values in a single variable
#list can store different data types

students = ["anshu", 35 ,"dehradun" , 35.5 ]
print(students)
print(type(students))
print(students[0]) #anshu
#slicing of list
print(len(students))#4
print(len(students[0]))#5
print(len(students[-2]))#8
print(students[0:4]) #['anshu', 35, 'dehradun', 35.5]
print(students[-4:1])#['anshu',]
print(students[-3:0])#[]
print(students[-3:2 ])#['35']
#MUTABLE
print(students[0])
print(students)
students[0] = "rahul"
print(students[0])
print(students) 

#list methods
'''List Methods

list = [2, 1, 3]

list.append(4) #adds one element at the end

[1,2,3]

list.sort( reverse=True) #sorts in descending order [3, 2, 1]

[3,1,2]

list.insert( idx, el ) #insert element at index

[2, 1, 3, 4]

list.sort() #sorts in ascending order

list.reverse() #reverses list'''

list1 = [2, 7,1,5,3,0]
list1.reverse()
print(list1)
list1.append(6)
#print(list1.append(6)) 
#it will print none because append, sort , etc method does not return anything
print(list1)
list1.sort()
print(list1)
list1.sort(reverse=True)
print(list1)
list1.reverse()
print(list1)
#list1.insert(Index , element)

list2 = ["anshu", "rahul", "sachin", "virat"]
print(list2)  
list2.insert(2, "saurav")
print(list2)

#list.remove(element) #removes 1st occurrence of element
list3 = [1,2,3,1,5,1]
print(list3)
list3.remove(1)
print(list3)
#list.pop() #removes element at given index and returns it. If index is not provided, it removes and returns the last element.
list4 = [1,2,3,4,5]
print(list4)
list4.pop() #5 removed
print(list4)
list4.pop(1) #2 removed
print(list4)

#Tuples in python
#tuple that let us create immutable sequences of items. 


x = (2,5,1,7,3,2)
print(x)
print(type(x))
y=(1,)
z= (1)
print(type(y)) #tuple 
print(type(z)) #int
#slicing work same as list
print(x[0:4]) #(2, 5, 1, 7)

#tuple methods
x.index(1) #returns the index of 1st occurrence of element in tuple
print(x.index(1))
print(x.count(2)) #returns the count of element occurence in tuple


#practice questions
#write a program to enter names of 3 movies and store them in a list. Then sort the list in alphabetical order and print it.

movies = [ ]
mov1 = input("enter 1st ")
movies.append(mov1)
mov2 = input("enter 2nd")
movies.append(mov2)
mov3 = input("enter 3rd")
movies.append(mov3)

print(movies)

# 2nd method 
music=[]
music.append(input("enter 1st music"))
music.append(input("enter 2nd music"))
music.append(input("enter 3rd music"))
print(music)
#palindrome means jisko age se padhe ya piche se sam matlab bane 
# like racecar, 
# in list e.g. = [1,2,3,2,1] , [1,"abc", "abc",1] , etc.
#WAP to check if a list contains a paildrome of elements.
shruti = []
shruti.append(input("letter"))
shruti.append(input("letter"))
shruti.append(input("letter"))
shruti.append(input("letter"))
x= shruti.copy()
shruti.reverse()# if we write x= shruti.reverse it will not return , become none , it will just reverse orignal value
if (x == shruti):
    print("list contain pailindrome")
else:
    print("list dont contain")

#Dictionary in Python
#Dictionaries are used to store data values in key:value pairs
#(key can be string , int , float , tuple only but value can be any data type)
#They are unordered, mutable(changeable) & don't allow duplicate keys

info = {
"name" : "apancollege",
"subjects" : ["python", "C", "Java"],
"topics" : ("dict", "set"),
"age" : 35,
"is_adult" : True,
12.99 : 94.4
}
print(info)
print(type(info))
print(info.keys()) #it will return all keys of dictionary
print(info.values()) #it will return all values of dictionary
print(info.items()) #it will return all key value pairs in form of list of tuples
print(list(info)) #it will return list of keys of dictionary
print(len(info)) #it will return number of key value pairs in dictionary
print(list(info.keys()))
print(list(info.values()))#it will return list of values of dictionary
print(len(list(info.keys())))#it will return number of keys in dictionary"""

print(info["name"])
print(info["topics"])
print(info["subjects"])
print(info["age"])
#print(info["anshu"])#this doesnt contain in dictionary so error will come
#to assign new value and add new value
info["name"] = "anshu"#assigning value
info["surname"]= "kumar" #adding new key and value

null_dict ={}
print(null_dict)
null_dict["name"]="anshu"
print(null_dict)

#NESTED DICTIONARIES
student1 = {
    "name" : "anshu",
     "subjects" :{
        "physics" : 85,
        "chemistry" : 90,
        "maths" : 95
    }
}
print(student1)
print(student1["subjects"])
print(student1["subjects"]["physics"])

print(student1["name"])#it will return value of key "name"
print(student1.get("name"))#it will return value of key "name"
#both above line will give same output but get method is better 
#because if we try to access key which is not present in dictionary it will return none instead of giving error

print(student1.update({"name":"rahul", "age": 20}))#it will update value of key "name" and add new key "age" with value 20
print(student1)
# alternating method to update
new_student = {"city" : "dehradun"}
student1.update(new_student)
print(student1)

# set in python
#set is the collection of the unordered items(jinka indexing nhi ho skta)
#each element in the set must be unique and immutable.
# boolean , int , string , tuple, float can be in set
# but list , dictionary cant be in set as they are mutable.







