class Person:
    def __init__(self, first_name, last_name, age):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age

class Student(Person):
    def __init__(self, first_name, last_name, age, student_id):
        super().__init__(first_name, last_name, age)
        self.student_id = student_id
        self.courses = []

    def add_course(self, course):
        self.courses.append(course)

    def show(self):
        print(self.first_name, self.last_name, self.age, self.student_id, self.courses)

s = Student("<Laiba", "Munir", 16, "S71")
s.add_course("Computer Networks")
s.add_course("Arts and Crafts")
s.show()