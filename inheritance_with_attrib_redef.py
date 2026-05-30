# Inheritance with attribute redefinition

class Human:
    height = 170


class Student(Human):
    height = 160


class Worker(Human):
    height = 180


print(Student.height)
print(Worker.height)
print(Human.height)