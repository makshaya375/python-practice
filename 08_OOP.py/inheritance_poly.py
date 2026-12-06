from abc import ABC,abstractmethod
class Shape:
    @abstractmethod
    def area(self):
        pass
class circle(Shape):
    def __init__(self,radius):
        self.radius=radius
    def area(self): 
        return 3.14 * self.radius** 2 
class Square(Shape):
    def __init__(self,side):
            self.side=side
    def area(self):
        return self.side**2
class pizza(circle):
     def __init__(self,toppings,radius):
       super().__init__(radius)
       self.toppings=toppings
Shapes=[circle(5),Square(5),pizza("pepperoni",8)]
for shape in Shapes:
     print(f"{shape.area()}cm^2")
    