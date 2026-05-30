# super()

class Hello:
    def __init__(self):
        print("Hello!")


class HelloWorld(Hello):
    def __init__(self):
        super().__init__()
        print("World!")


hello = HelloWorld()


# super() with attributes

class Class1:
    var = 20

    def __init__(self):
        self.var = 10


class Class2(Class1):
    def __init__(self):
        print(self.var)

        super().__init__()

        print(self.var)
        print(super().var)


obj = Class2()


# super() in the inheritance chain
class Grandparent:
    def about(self):
        print("I am Grandparent")

    def about_myself(self):
        print("I am Grandparent")


class Parent(Grandparent):
    def about_myself(self):
        print("I am Parent")


class Child(Parent):
    def __init__(self):
        super().about()
        super().about_myself()


child = Child()


# Multiple Inheritancr with super()

class Computer:
    def __init__(self):
        super().__init__()
        self.memory = 128


class Display:
    def __init__(self):
        super().__init__()
        self.resolution = "4K"


class SmartPhone(Display, Computer):
    def print_info(self):
        print(self.resolution)
        print(self.memory)


iphone = SmartPhone()
iphone.print_info()