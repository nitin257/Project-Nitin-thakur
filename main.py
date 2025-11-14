x = 34
y = "Nitin"
a = True
print(x)
print(y)

print(type(x))
print(type(y))
print(type(a))

a = 45
print(bool(a))
a = 0
print(bool(a))

myvar = 34
x,y,z = "30","40","50"
print(x)
x= "30","40","50"
print(x)

x=y=z="abc"
print(z)

#get a number by user
n = int(input("Enter a number"));

if n>5:
    print("n is greater than 2")
else:
 print("false") 



fruits= ["apple","banana","cherry"]
a =b=c= fruits
print(type(a))
x,y,z = fruits
print(y)

var = [2,4,7,8,34,50]
print(type(var))

x="python"
y = "is"
z = "good"
print(x+y+z)

print("Hello World")

mylist = [1,2,3,4,5,6]

mylist.append("apple")



print(mylist)

mylist.append('xyz')
print(mylist)

mylist.remove("apple")
print(mylist)

mylist.pop()
print(mylist)

mylist.clear()
print(mylist)

list1 = [1,2,3]
list2 = [4,5,6]
list1.extend(list2)
print(list1)

list1.remove(6)
print(list1)

list1.pop()
print(list1)

list0 =[]
list0.append(1)
print(list0)

list0[0]='hello'
print(list0)

list2 = [1,2,3,4,4,4,5,6]
for x in list2:
    print(x)

list3 = [2,5,18,1,4,8,29,16,3,6,12,19,25,21,7,23,10,27,14,22,26,9,17,13,28,30,11,24,20,15] #sort 1 to 30
list3.sort()
print(list3) 
list3.sort(reverse=True)
print(list3)    

text = "hello"
print(text.upper())
print(text.lower())
print(text.strip())
print(text.replace("hello","e"))
print(text.split())

#x = 5
#y = "hello"
#print(x+y)

x = "bob"
y = 20
print(f"my name is {x} and my age is {y}")


x = 20
x *= 4
print(x)
x /= 6
print(x)
x -= 8
print(x)
x += 19
print(x)

y = 2
y **= 4
print(y)
y %= 5
print(y)

y = 12
y //= 6
print(y)

a = 5
b = 10
print(a==b)
print(a!=b)
print(a>=b)
print(a<=b)
print(a<b)
print(a>b)

x = 5
y =x
print(x is y)
z = 10
print(z is x)
print(z is not x)

students = {"name":"chander","age":30,"grades": "A"}
print(students)

age = 17
if age>=18:
    print("you are an adult")
elif age ==17:
    print("You are not an adult")

else : print("you are not an adult")    

marks = 85
if marks >= 90:
    print("Grade A+")
elif marks >= 75:
    print("Grade A")
elif marks >= 60:
    print("Grade B")
else : print("Grade D") 

x = 15
if x > 10:
    print("x is greater than 10")
    if x > 20:
       print("x is greater than 20"   )
    else: print("x is not greater than 20")    

x = 10
if x >= 10:
    print("x is greater than or equal to 10")
    if x > 20:
       print("x is greater than 20"   )
    else: print("x is not greater than 20")


x = int(input("Enter the number"))
if x % 2==0:
    print("x is even")
else: print("x is odd")    


age = int(input("enter the age"))
if age >=18:
    print("You are eligible for driving")
else : print("You are not eligible for driving")    


fruits = ["apple","banana","cherry"]
for x in fruits:
  print(x)

word = "python"
for x in word:
   print(x)

for i in range(5):
    print(i)

for i in range(1,10,2):
    print(i)    

for i in range(1,4):
    for j in range(1,3):
        print(f"i ={i},j={j}")

for i in range(1,6):
    if i == 4:
        break        
    print(i)

for i in range(1,6):
    if i == 4:
        continue      
    print(i)    

for i in range(1,21): #1st question
    print(i)    


for x in range(1,31): #2nd question
    if x % 2==0:
     print(x)    

list = ["black","white","pink"] #3rd question
for x in list:
 print(x)

for i in range(1,11):
        print(f"3*{i}={3*i}") 


for i in range(1, 4):   #4th question
    for j in range(1, 4):      
        print(i * j, end="\t") 
    print()                    


def a():
    print("hello, python")

a()    

def great(name):
    print(f"hello,{name}")

great("bob")
great('alice')

def add(a,b):
    return a+b

a = add(5,9)
print(a)

def multiply(a,b):
    return a*b

a = multiply(5,9)
print(a)

def divide(a,b):
    return a/b

a = divide(5,9)
print(a)

def subtract(a,b):
    return a-b

a = subtract(5,9)
print(a)

def greet(name="student"):
    print(f"Hello,{name}")

greet()
greet("Alice")

x=10
def my_func():
    y = 5
    print("inside",x,y)

my_func()
print("Outside",x)
#print(y) 

def greet():     #1st question
    print("Hello")
greet()

def add(x,y):    #2nd question
    return x+y
z = add(5,9)
print(z)


#3rd question
a=7 #a is global variable  
def my_func():     
    b = 12 #b is local variable
    print("inside",a,b)

my_func()
print("Outside",a)
#print(b)  #this will throw an error that b is not defined as it is local variable.

class Car:
    def __init__(self,brand,color):
        self.brand = brand
        self.color = color
    def drive(self):
        print(f"{self.color}{self.brand}is driving🏎️")

car1 = Car("Mercedes G-Wagon","Black")
car2 = Car("Buggati Chiron","White")       

car1.drive()
car2.drive()

import array

numbers = array.array("i",{1,2,3,4,5})
print(numbers)

from numpy import random
x=random.randint(100)
print(x)

x = random.rand()
print(x)
print(type(x))

[34]
[1,2,3,4,5]
[[1,2,3],
 [4,5,6]]


[[[1,2,3],
 [4,5,6]]
[[7,8,9],
 [10,11,12]]]


from numpy import random
#x = random.randint(100,size=5) #1d array
#print(x)


#x = random.randint(100,size=(3,5)) #2d array
#print(x)

#x = random.randint(100,size=(2,3,5)) #3d array
#print(x)


#x = random.randint(100,size=(2,2,3,5))  #4d array
#print(x)

#x = random.choice([3,5,7,9])
#print(x)

#x = random.choice([4,5,6],size=5) #1d array
#print(x)

#x = random.choice([4,5,6],size=(2,3,5)) #3d array
#print(x)

import pandas as pd
'''data = [10,20,30,40]
x = a.Series(data)
print(x)

data1 = {"Name":["Alice","Bob","Charlie","David"],
         "Age":[24,27,22,32],
         "City":["Delhi","Mumbai","Chennai","Kolkata"]
         }
df = a.DataFrame(data1)
print(df)'''

import numpy as np
a = np.array([1,2,3,4])
b = pd.Series(a)
print(b)

data = {"Math":90,"Science":86,"English":78}
a = pd.Series(data)
print(a)

df = pd.read_csv("D:\Downloads\crocodile_dataset.csv")
print(df.head())
print(df.tail())















    






    
