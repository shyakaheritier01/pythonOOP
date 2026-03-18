# Parent class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        print(f"Hello, my name is {self.name} and I am {self.age} years old.")


# Child class inherits from Person
class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)  # call parent constructor
        self.student_id = student_id

    def study(self):
        print(f"{self.name} is studying. Student ID: {self.student_id}")


# Another child class
class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def teach(self):
        print(f"{self.name} is teaching {self.subject}.")


# Create objects
student1 = Student("Alice", 20, "S123")
teacher1 = Teacher("Bob", 35, "Math")

# Call methods
student1.greet()      # inherited from Person
student1.study()      # specific to Student

teacher1.greet()      # inherited from Person
teacher1.teach()      # specific to Teacher