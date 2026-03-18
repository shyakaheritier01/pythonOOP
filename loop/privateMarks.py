class Student:
    def __init__(self, marks):
        self.__marks = marks

    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
            print("Marks set successfully")
        else:
            print("Invalid marks")

    def get_marks(self):
        return self.__marks


# 👉 create object OUTSIDE class
markst = Student(65)

markst.set_marks(85)

print("Marks:", markst.get_marks())