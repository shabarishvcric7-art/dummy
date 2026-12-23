#Example 1 --single inheritance
class A:
    a= 10
    def m1(self):
        print("This is m1 method from class A", self.a)

class B(A): 
    a =20
    def m2(self):
        print("This is m2 method from class B", self.a)
    
obj = B()
obj.m1()

#Example 2 --multiple inheritance
class A:
    def m1(self):
        print("This is m1 method from class A") 
class B:
    def m2(self):
        print("This is m2 method from class B")

class C(A, B):
    def m3(self):
        print("This is m3 method from class C")

obj = C()
obj.m1()
obj.m2()
obj.m3()

#Example 3 --multilevel inheritance
class A:    
    def m1(self):
        print("This is m1 method from class A") 
class B(A):
    def m2(self):
        print("This is m2 method from class B")

class C(B):
    def m3(self):
        print("This is m3 method from class C")

obj = C()
obj.m1()
obj.m2()
obj.m3()

#Example 4 --Hierarchical inheritance
class A:
    def m1(self):
        print("This is m1 method from class A")
class B(A):
    def m2(self):
        print("This is m2 method from class B")

class C(A):
    def m3(self):
        print("This is m3 method from class C")

obj_b = B()
obj_b.m1()
obj_b.m2()

obj_c = C()
obj_c.m1()
obj_c.m3() 

 