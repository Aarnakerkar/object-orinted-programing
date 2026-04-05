class pug:
    species="dog"
    def __init__(self,name,age):
        self.name=name
        self.age=age
ob=pug("milo",12)
print("i have a ",ob.species)
print("it's name is",ob.name)
print("it's age is ",ob.age)