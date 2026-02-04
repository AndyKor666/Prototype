from Shape import Shape

class Rectangle(Shape):
    def __init__(self, source=None, x=0, y=0, color="black", width=0, height=0):
        if source:
            super().__init__(source)
            self.width = source.width
            self.height = source.height
        else:
            self.x=x
            self.y=y
            self.color=color
            self.width=width
            self.height=height

    def clone(self):
        return Rectangle(source=self)
