class parrot:
    species="bird"
    def __init__(self,name,age):
        self.name=name
        self.age=age
ob=parrot("Tom",12)
print("i have a ",ob.species)
print("it's name is",ob.name)
print("it's age is ",ob.age)