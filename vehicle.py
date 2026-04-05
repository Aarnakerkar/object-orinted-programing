class vehicle:
    def __init__(self,speed,color):
        self.speed=speed
        self.color=color
ob=vehicle(200,"blue")
print("my vehicle's speed is",ob.speed)
print("my vehicle's color is",ob.color)