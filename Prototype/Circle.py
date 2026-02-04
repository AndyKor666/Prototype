from Shape import Shape

class Circle(Shape):
    def __init__(self, source=None, x=0, y=0, color="red", radius=0):
        if source:
            super().__init__(source)
            self.radius=source.radius
        else:
            self.x=x
            self.y=y
            self.color=color
            self.radius=radius

    def clone(self):
        return Circle(source=self)
