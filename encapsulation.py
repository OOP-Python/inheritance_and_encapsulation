class Human:
    name = "Nick"
    _age = 20
    __salary = 1000


person = Human()

print(person.name)
print(person._age)

# print(person.__salary)  # wrong

print(person._Human__salary)