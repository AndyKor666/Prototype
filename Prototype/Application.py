from Rectangle import Rectangle
from Circle import Circle

class Application:
    def run(self):
        Recoriginal=Rectangle(
            x=13,
            y=27,
            color="black",
            width=234,
            height=49
        )
        Circoriginal=Circle(
            x=13,
            y=27,
            color="red",
            radius=69
        )
        copy=Recoriginal.clone()
        print("--- RECTANGLE ---")
        print("-----------------")
        print(">> Width:",copy.width)
        print(">> Height:",copy.height)
        print(">> Color:",copy.color)
        print("-----------------\n")

        copy=Circoriginal.clone()
        print("--- CIRCLE ---")
        print("--------------")
        print(">> Radius:",copy.radius)
        print(">> Color:",copy.color)
        print("--------------\n")
