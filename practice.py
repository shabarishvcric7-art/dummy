# class myClass: 
    
#     def __init__(self,name): 
#         self.name = name

#     def add(self): 
#         print("Hello " + self.name)
# obj = myClass("shabarish")
# obj.add()

# class anotherClass: 
    
#     def __init__(self,account_number,IFSC,branch,name): 
#         self.account_number = account_number
#         self.IFSC = IFSC
#         self.branch = branch
#         self.name = name

#     def display(self): 
#         print("Account number: " + str(self.account_number))
#         print("IFSC: " + self.IFSC)
#         print("Branch: " + self.branch)
#         print("Name: " + self.name)
        
# obj2 = anotherClass(185201002639,"ICIC0000558","Infosys, Mysore","Shabarish V")
# obj2.display()
# obj3 = anotherClass(1234567890,"HDFC0001234","Infosys, Bangalore","John Doe")
# obj3.display()

#Example for local variable , Global variable and class variable
a = 10  # global variable 
class example: 
    b = 20 
    a = a + 10# class variable 
    def example_method(self):
        c = 30 # local variable 
        print("Global variable: ", a)
        print("Class variable: ", self.b)
        print("Local variable: ", c)
obje = example()
obje.example_method()
print(a)
print(obje.a)

