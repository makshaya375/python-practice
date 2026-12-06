#super-funs used in child class to call method from parent class
class Shape:
    def __init__(self,colour,is_filled):
        self.colour=colour
        self.is_filled=is_filled
    def describe(self):
        print(f"It is {self.colour} is {'filled' if self.is_filled else 'not filled'}")
class Circle(Shape):
    def __init__(self,colour,is_filled,radius):
        super().__init__(colour,is_filled)
        self.radius=radius
    def describe(self):
            super().describe()
            print(f"It is a circle with a area of {3.14 * self.radius*self.radius}cm^2")
circle=Circle(colour="red",is_filled=True,radius=5)
circle.describe()