class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        self.grades.append(grade)

    def average(self):
        total = 0

        for grade in self.grades:
            total += grade

        return total / len(self.grades)

    def show(self):
        print("Talaba:", self.name)
        print("Baholar:", self.grades)
        print("Ortacha:", self.average())

students = []

s1 = Student("Ali")
s1.add_grade(90)
s1.add_grade(85)
s1.add_grade(88)

students.append(s1)

for student in students:
    student.show()
