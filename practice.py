'''create a class which takes 3 subject marks as input and returns the average marks'''

'''1.'''
class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def get_avg(self):
        s=0
        for val in self.marks:
            s+=val
        print(self.name,"my mark is:",sum/3)
s1=Student("Rajasri",[99,98,97])
s1.get_avg()
# s1.name="prakrithi" through this step we can change attribute names
s1.get_avg()
        




'''2.'''
class Student:
    def __init__(self, name, su1, su2, su3):
        self.name = name
        self.su1 = su1
        self.su2 = su2
        self.su3 = su3

    def average(self):
        sums = self.su1 + self.su2 + self.su3
        av = sums // 3  # Integer division for average
        return av
student1 = Student("John", 85, 90, 78)
avg = student1.average()  # No need to pass marks again
print(avg)  # Output: 84


'''there is lot of redundancy here:'''
class Student:
    def __init__(self,name,su1,su2,su3):
        self.name=name
        self.su1=su1
        self.su2=su2
        self.su3=su3
    def average(self,su1,su2,su3):
        sums=su1+su3+su2
        av=sums//3
        return av
student1 = Student("John", 85, 90, 78)
avg = student1.average()  # No need to pass marks again
print(avg)  # Output: 84


'''Let's break down this Python class step by step to understand every word and line:
python
Copy code
class Student:
class: This keyword is used to define a class. A class is a blueprint for creating objects that share common properties and behaviors.
Student: The name of the class. It represents a student and will store information related to a student's name and three subject marks.
python
Copy code
    def __init__(self, name, su1, su2, su3):
def: This keyword is used to define a function.
__init__: This is a special method in Python (also called a constructor) that is automatically called when an object of the class is created. It initializes the object with data.
self: Refers to the current instance of the class. It's required as the first parameter in every method in a class. It allows access to the instance variables and other methods of the class.
name, su1, su2, su3: These are parameters to the __init__ method. They are used to pass the student's name and marks in three subjects when creating an object of the class.
python
Copy code
        self.name = name
        self.su1 = su1
        self.su2 = su2
        self.su3 = su3
self.name = name: This assigns the value of the parameter name to the instance variable self.name. Each instance of the class will have its own name.
self.su1 = su1: Similarly, this assigns the value of the parameter su1 (marks of the first subject) to the instance variable self.su1.
self.su2 = su2: Assigns the value of su2 (marks of the second subject) to self.su2.
self.su3 = su3: Assigns the value of su3 (marks of the third subject) to self.su3.
These lines initialize the object with the name and marks for three subjects when an object is created.

python
Copy code
    def average(self, su1, su2, su3):
This is another method named average. It calculates the average marks.
self: As mentioned earlier, this refers to the instance of the class.
su1, su2, su3: These are parameters to the average method. They represent the marks of the three subjects passed to this method.
python
Copy code
        sums = su1 + su3 + su2
This line calculates the sum of the three subject marks (su1, su2, su3) and stores it in the variable sums.
python
Copy code
        av = sums // 3
This line calculates the average by performing integer division (using //, which truncates decimal places) of the total sum by 3 (since there are 3 subjects). The result is stored in av.
python
Copy code
        return av
This line returns the value of av, which is the calculated average, to wherever the method average is called.
How it all works:
When an object of the Student class is created, the __init__ method runs and initializes the student's name and subject marks.
The average method can be called to compute the average of the marks.
Example usage:

python
Copy code
student1 = Student("John", 85, 90, 78)
avg = student1.average(student1.su1, student1.su2, student1.su3)
print(avg)  # Output: 84
This code creates a student object with marks, computes the average, and prints it.






You said:
is it correct 
ChatGPT said:
ChatGPT
The logic in your code works, but there's a redundancy in passing the subject marks (su1, su2, su3) to the average method. Since su1, su2, and su3 are already instance variables (accessible through self), you don't need to pass them as parameters again in the average method.'''


        