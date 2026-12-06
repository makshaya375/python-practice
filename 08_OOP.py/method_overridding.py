#run time polymorphism
#method binding happens at run time
class Father:
    def __init__(self):
        print("father constructor")
    def say_hello(self):
        print("hello from father")
class Child(Father) :
    def __init_(self):
        print("child constructor")
    def say_hello(self,name):
        print("hello from child",name)
child=Child()
child.say_hello("hi")
father=Father()
father.say_hello()
