def scope_test():
    def do_local():
        spam = "local spam"

    def do_nonlocal():
        nonlocal spam
        spam = "nonlocal spam"

    def do_global():
        global spam
        spam = "global spam"

    spam = "test spam"
    #print("Original assignment inside of fuc:", spam)
    #do_local()
    #print("After local assignment inside of fuc:", spam)
    #do_nonlocal()
    #print("After nonlocal assignment inside of fuc:", spam)
    #do_global()
    #print("After global assignment inside of fuc:", spam)


class MyClass:
    def __init__(self):
        self.data = []

    i: int = 12345

    def f(self):
        return "hello, world"


class Complex:
    def __init__(self, realpart: int | float, imagpart):
        self.r = realpart
        self.i = imagpart


class Dog:
    kind = "canine"

    def __init__(self, name="Unknown"):
        self.name = name
        self.tricks = []

    def add_tricks(self, trick):
        self.tricks.append(trick)


def f1(self, x, y):
    return min(x, x+y)

class C:
    f = f1

    def g(self):
        return "hello, world"
    
    h = g


class Bag:
    def __init__(self):
        self.data = []

    def add(self, x):
        self.data.append(x)

    def addtwice(self, x):
        self.add(x)
        self.add(x)


if __name__ == "__main__":
    #spam = "global test"
    #print("Origainal global assignment:", spam)
    #scope_test()
    #print("In global scope:", spam)

    x = MyClass()
    #print(x.i)
    #print(x.f())
    #x.data.append(1)
    #print(x.data[0])

    y = Complex(1.0, 2.3)
    #print(y.r, y.i)

    #x.counter = 1
    #while x.counter < 10:
    #    x.counter = x.counter * 2
    #print(x.counter)
    #del x.counter

    #xf = x.f
    #for _ in range(4):
    #    print(xf())
    
    #d = Dog()
    #e = Dog("Buddy")
    #print(d.kind)
    #print(d.name)
    #print(e.kind)
    #print(e.name)

    #e.add_tricks("play dead")
    #d.add_tricks("roll over")
    #print(f"{d.name}'s strick is {d.tricks[0]}")
    #print(e.tricks)

    #c = C()
    #print(c.f(3, -1))
    #print(c.h())

