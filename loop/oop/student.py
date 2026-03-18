class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"My name is {self.name} and I am {self.age} years old")


# Create objects OUTSIDE the class
student1 = Student("Shyaka", 29)
student2 = Student("Mugisha", 30)

# Call methods
student1.introduce()
student2.introduce()