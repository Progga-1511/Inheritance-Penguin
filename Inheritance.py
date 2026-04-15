class dad:

    def __init__(self, eyes, intelligence):
        self.eyes= eyes
        self.intelligence=intelligence
    def display(self):
        print("Your eyes color is: ", self.eyes)
        print("You are intelligent. ", self.intelligence)

class son(dad):

    def __init__(self, name, age, eyes, intelligence):
        self.name=name
        self.age=age
        self.eyes=eyes
        self.intelligence=intelligence
        dad.__init__(self, eyes, intelligence)

obj=son("Penguin Progga", 8, "brown", True)
obj.display()
print(obj.name)


class Person(object):

    def __init__(self, name, idnumber):
        self.name=name
        self.idnumber=idnumber
    def display(self):
        print(self.name)
        print(self.idnumber)

class Employee(Person):

    def __init__(self, name, idnumber, salary, post):
        self.salary=salary
        self.post=post
        Person.__init__(self, name, idnumber)

a= Employee("Penguin Progga", 151111, 112239, "Intern")
a.display()
print(a.salary)
print(a.post)


class Bird:

    def __init__(self):
        print("Bird id ready!")
    def whoisthis(self):
        print("Bird")
    def swim(self):
        print("Swim faster!")

class Penguin(Bird):

    def __init__(self):
        super().__init__()
        print("Penguin is ready!")
    def whoisthis(self):
        print("Penguin")
    def run(self):
        print("Run faster!")

peggy=Penguin()
peggy.whoisthis()
peggy.swim()
peggy.run()