# Example 1 
# method overridden 

class A: 
    def m1(self):
        print("This is m1 method from class A")

class B(A):
    def m1(self):
        print("This is m1 method from class B")

class C(B):
    def m1(self):
        print("This is m1 method from class C")
        super().m1() # calling parent class method
        
obj = C()
obj.m1()