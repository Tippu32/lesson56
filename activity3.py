class parrot:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def sing(self):
        print("I am a parrot and i can sing")
    def dance(self):
        print("I am a parrot and i can dance")
p1=parrot("Polly",5)
p1.sing()
p1.dance()
