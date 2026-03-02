class Student:
    c="srit"  
    name="abc"

    def __init__(self,name,marks,roll):
        # we can either value as rajasri or name as variables value if we want to create first only for 1 student then we can give value as rajasri else we can give variable value as parameter that are passed in constructor or method
        self.name="Rajasri"
        self.rollnumber=roll
        self.marks=100
    @staticmethod
    def vas():
        print("my name is vasavi")
    def hello(self):
        print("hi",self.name)
    def welcome(self):
        print("www")
    def garden(self):
        return self.c
s1=Student("rajasri",100,3283)
print(s1.name)
s1.hello()
s1.welcome()
s1.garden()



class Garden:
    def __init__(self):
        self.flower=False
        self.fruit=False
        self.veggies=False
    def blossom(self):
        self.flower=True
        self.fruit=True
        print ("true")
g=Garden()
g.blossom()
del g
del g.fruit


class Password:
    def __init__(self,username,password):
        self.__passw=password
        self.user=username
    def reset_password(self):
        # the below print statement doesn't raise an error because we used private attribute inside same class itself
        print(self.__passw)
    # this is private method
    def __hello(self,name):
        print("hello person!")
    def welcome(self):
        self.__hello(self.name)
a=Password("leetcode","abcde")
print(a.username)
# print(a.__passw) raises an error because it is outside the class

# now the below print(a.welcome()) invokes self.__hello and prints hello person 
print(a.welcome())


class Base_class:
    def start(self):
        pass

class Child_class(Base_class):
    def company(self):
        pass


# multilevel inheritance:
class Car:
    @staticmethod
    def start(): 
        print("car started")
    @staticmethod
    def stop():
        print("car stopped")
class Tata(Car):
    def __init__(self,brand):
        self.brand=brand
class Indica(Tata):
    def __init__(self,type):
        self.type=type
car1=Indica("diesel")
car1.start()



# multiple inheritance:
class A:
    varA="welcome to class A"
class B:
    varB="welcome to class B"
class C(A,B):
    varC="welcome to class C"
c1=C()
print(c1.varA)
print(c1.varB)
print(c1.varC)


# usage of super() method:
class Cycle:
    def __init__(self,type):
        self.type=type
    @staticmethod
    def start():
        print("car started..")
    @staticmethod
    def stop():
        print("car stopped")
class Bicycle(Cycle):
    def __init__(self, type,name):
        super().__init__(type)
        self.name=name
bicycle=Bicycle("MissIndia","mechanical")
print(bicycle.type)


# property :
class Student:
    def __init__(self,phy,chem,math):
        self.phy=phy
        self.chem=chem
        self.math=math
        @property
        def percentage(self):
            return str((self.phy+self.chem+self.math)/3)+"%"
stu1=Student(98,97,96)
print(stu1.percentage)
stu1.phy=89
print(stu1.percentage)


class Computer:
    def __init__(self):
        self.name="Jaihanuman"
        self.age=1000
    def compare(self,other):
        if self.age==other.age:
            return True
        else:
            return False
        
c1=Computer()
c2=Computer()
print(c1.name) 
print(c2.name)
print(c1.compare(c2))
# so both will print "Jaihanuman" 
# self is very important because self is pointer which refers to current particular object without explicitly passing it as argument c1.init() implicitly self is passed and that particular method will be invoked for that object

# inner class:
class Student:
    def __init__(self,name):
        self.name=name
        self.lap=self.Laptop()
    class Laptop:
        def __init__(self):
            self.brand='HP'
            self.cpu='i5'
            self.ram=8
s1=Student("Rajasri")
s2=Student("Jaishrikrishna")
# s1.lap.brand we can do this below steps if this step is confusing
l1=s1.lap
l2=s2.lap
# lap1=Student.Laptop() this object is for Laptop which means Laptop is inside of Student



class Parent:
    def greet(self):
        print("Hello from Parent!")

class Child(Parent):
    def greet(self):
        print("Hello from Child!")
        super().greet()  # Call the parent class's method

# Usage
child = Child()
child.greet()
# Output:
# Hello from Child!
# Hello from Parent!


'''When to Use Each?
Use inheritance when:

You want the child class to automatically acquire the properties and behaviors of the parent class.
The parent class's methods and attributes are sufficient, or you plan to extend them.
Use super() when:

You override a method in the child class but still need to invoke the parent class’s implementation of that method.
You need to initialize the parent class in a child class constructor.'''
class C(A,B):
    def __init__(self):
        super().__init__()
'''now what happens is first it invokes c's method, then A's method but it doesn't invoke B which is also Parent class for C so in this kind of cases we use Method Resolution Order: '''
'''Duck Typing : if a bird swims like duck it is said to be duck 
if if a bird quacks like duck it is said to be duck so which means eg:
    x=5
    x="Duck" here once x=5 which means integer object and behaves like integer itself
    whereas x="Duck" is string object and memory allocates space as for string and behaves like stirng eg : 
    class Vs:
        def execute(self):
            print("executing")
            print("coding")
    class Py:
        def execute(self):
            print("compiling)
            print("coding")
            print("executing")
    class Laptop:
        def code(self,ide):
        ide.execute()      
    ide=Py()
    lap1=Laptop()'''


        
        
'''instance methods are acessors and mutators : when we want to just fetch the value we use acessors and when we want to update we use mutators method eg : 
class Student:
    sc="gcs"
    def __init__(self,m1,m2,m3):
        self.m1=m1
        self.m2=m2
        self.m3=m3
    def avg(self):
        return(self.m1+self.m2+self.m3)/3
    def getm1(self):
        return self.m1
s1=Student(34,47,32)
s2=Student(89,32,12)
print(s1.avg())
now here getm1 is acessor method whereas avg is mutator methods'''


'''when we want to work with class variables then we use class methods @classmethod
def name(cls): 
obj.name()'''









'''creating class-- syntax is class Class_Name:'''


'''Object creation syntax : variable_name=Class Name(pass parameters which are passed in class methods and which we want to invoke accordingly)

all this is written outside class'''

'''def __init__(self): is a default constructor
2. def __init__(self,a,b,c): is a parameterised constructor'''

'''c,name is class attribute which means it can be applied for any object in the class and has same value for every object'''

'''__init__ gets invoked during the object creation to implement the object'''

'''self is a parameter which helps to refer only for particular objects'''

'''self.name,self.rollnumber,self.marks are all instance/object attributes and has higher priority than class attributes when have same variablename like name in our class'''


'''in class we have data(attributes which means properties that we can apply on objects) and methods which help in performing that property '''


'''methods are functions that belong to objects

def hello(self):
        print("hi",self.name)
s1=Student("karan")
s1.hello()'''

 
'''static methods: methods that don't use the self parameter(they work at class level not on objects as we donot have self parameter here if there is self parameter it points to objects)

to implement static method we should definetely use decorator @static method in simple terms decorators means its a function which takes another function as input and gives output as another function

defination of decorator : Decorators allow us to wrap another function in order to extend(without modifying the orginal function we can pass the function for which we want to add some more behaviour in another function) the behaviour of the wrapped function wihtout permanently modifying it'''


'''OOPS 4 Pillars are: 
        1.Abstraction
        2.Encapsulation
        3.Inheritance
        4.Polymorphism'''

'''Abstraction : hiding the implementation details of class and only showing the essential features to the user'''


'''Encapsulation : Wrapping data and functions into a single unit(object)

in simple terms encapsulation means there exists class and attributes,functions and objects(out of the class but related to class) within it is called Encapsulation'''


'''del keyword : used to delete object properties or object itself , objects occupies some space in memory so as to perform above delete operations we can use del keyword 

syntax is as follows : del object.variable(the property that we want to delete)
del objectname'''

'''private attribute and methods : are meant to be used only within the class and are not accessible from outside the class 

syntax to create private attribute and method is just place '__' before attribute or method names'''

'''Inheritance : when one class(child/derived) derives the properties and methods of another class(parent/base)'''

'''Super() method is used to access methods of the parent class '''


'''class method : a class method is bound to the class and receives the class as an implicit first argument 

Note : static method cann't access or modify class state adn generally for utility

Syntax : 
class Student:
    @classmethod
    def college(cls):
        pass

Purpose of class method is 
class Person:
    name="abc
    def changeName(self,name):
        self.name=name
p1=Person()
p1.changeName("rajasri)
print(p1.name)
print(Person.name)

# now we have name class variable in class Person and method variable name(referred for object) now self.name=name changes only attribute variable whereas class variable remains unaffected 

so to affect class variable once we modify in some methods within the same class with same variable name as class variable name then we use classmethod decorator

to acheive that then we can do in 3 ways : 
in 
***1.*** :
def changeName(self,name):
    Person.name=name

***2*** :
or we can do it another way in 
def changeName(self,name):
    self __class__.name=name
then our class variable also gets altered
self is an like an  object

***3*** :
or we can do 
@classmethod
def changeName(cls,name):
cls.name=name 
now with this method our class variable with same instance variable name gets altered
'''


'''static methods where there will be no parameters

class methods where there will be cls parameters as first parameters and remaining parameters

instance methods where self is the first parameters passed and remaining there are remaining parameters'''



'''property : we use @property decorator on any method in the class to use the method as a property'''

'''class Student:
def __init__(self,phy,chem,math):
    self.phy=phy
    self.chem=chem
    self.math=math
    self.percentage=str((self.phy+self.chem+self.math)/3) + %
stu1=Student(98,97,99)
print(stu1.percentage) results 99%
there was miswritten of 98 over 89 so to override it what we do is 
stu1.phy=89
print(stu1.phy) which will result 89 but 
print(stu1.percentage) results 99% even after modification of phy which is wrong so as one attribute phy is changed entire percentagees should also change so we use @property'''

'''overloading means we have same method name but arguments are different or  no of arguments are different or type of arguments are different then it is said be overloading'''

'''method overloading:
class Student:
    def add(a,b):
    def add(a,b,c): '''

'''method overriding : 
class Student:
    def add(self,a,b):
class Empl:
    def add(self,c,d):'''

'''abstract class and abstract methods in abstract class we need to have atleast one abstract method and the classes which inherits the absract class should implement the abstract methods without fail and we can't create objects for abstract class 
eg:
from abc import ABC,abstractmethod
class Computer(ABC):
    @abstractmethod
    def process(self):
        pass
class Laptop(Computer):
    def process(self):
        print("its running")
com1=Laptop()
com1.process()'''


'''polymorphism : operotor overloading : when the same operator  is allowed to have different meaning according to the context

normal + is applicable only for those datatypes(class like str,int) where + is defined method as if we have + operator perform addition or concatination but if we want to perform between objects they donot work because we have created objects from our classes which we created and we didn't define any add method so this will raise an error if we add two objects so what we can do is define add method and variables of objects and return result 
eg:
class S:
    def __init__(self,m1,m2):
    self.m1=m1
    self.m2=m2
    def __add__(self,other):
    m1=self.m1+other.m1
    m2=self.m2+other.m2
    s3=Student(m1,m2)
    return s3
    def __gt__(self,other):
    r1=self.m1+self.m2
    r2=other.m1+other.m2
    if r1>r2:
        return r1 is gretater
if s1>s2:
    print("S1 wins")
else:
    print("S2 wins")

operators and dunder functions :
a+b   a.__add__(b)
a-b   a.__sub__(b)
a*b   a.__mul__(b)
a/b   a.__truediv__(b)
a%b   a.__mod__(b)'''


'''dunder  : when we need to define logic for some with already existing operators then we can used dunder method  
class Complex:
def __init__(self,real,img):
    self.real=real
    self.img=img
def showNumber(self):
print(self.real,"i+",self.img,"j")

def __add__(self,num2):
    newReal=self.real+num2.real
    newImg=self.img+num2.img
def __sub__(self,num2):
    newReal=self.real-num2.real
    newImg=self.img-num2.img
    return Complex(newReal,newImg)
num1=Complex(1,3)
num1.showNumber()
num=Complex(4,6)
num.showNumber()
num3=num1-num2
num3.showNumber()'''


'''types of variables are instance and class(static) variables they differ with the scope of the variable'''

'''types of methods are class, instance ,static 
    1. class methods work with class variables and the parameter should be passed to them is cls and we need to use @classmethod before them
    
    2. instance methods works with instance variables and the parameter should be passed to them is self. 
    
    3. static methods works without any variables and there is no parameter should be passed to the method and we need to write @staticmethod before static methods.'''

'''exception : 
a=5
b=0
try:
    print(a/b)
except Exception:
    print("Hey you cannot divide a number by zero")
print("welcome")'''

'''except Exception as e which means so that we are representing the object somewhere and then we can print exception also like print(e) which will tell us what runtime error we are facing'''


  

