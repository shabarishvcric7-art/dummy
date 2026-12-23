import sys 
sys.path.append("c:/dummy_workspace/test_folder/package1")

a = 10 
print (a)
class newclass:
    def __init__(self,a):
        self.a =a
    def display(self):
        print(self.a)
obj = newclass(a)
obj.display()






