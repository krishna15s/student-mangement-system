class student:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def show(self):
        print("Name :",self.name)    
        print("Age :",self.age) 

s = student("Krishna",22)


s.show()