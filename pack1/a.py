
def m1():
    print("This is pack1")


class A: 
    def hi(self):
        print("This is my first method")
        
    a = 20 
    b = 30
    def hello(self):
        print("This is my second method", self.a, self.b)
        print("this is my another print statement" + str(self.a) + str(self.b))
        
obj = A()
obj.hi()
obj.hello()
m1()