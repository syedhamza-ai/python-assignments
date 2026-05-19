'''class calculator:
    def addition(self,x,y):
        print(x+y)
    addito
    def subtract(self,x,y):
        print(x-y)
    
    def multiply(self,x,y):
        print(x*y)
    
    def divide(self,x,y):
        print(x/y)
    divide()'''

# class student:
#     def __init__(self, name, fname, id):
#         self.name = name
#         self.fname = fname
#         self.id = id
#     def print_std(self):
#         print(f"Name: {self.name},Fname: {self.fname},ID: {self.id}")

# class list_of_std:
#     def __init__(self,name):
#         self.all_stds = []

#     def add_std(self,name):
#         self.all_stds.append(std)


#     def delete_std(self,index:int) -> student:
#         return self

#     def print_all_stds(self):
#         print(f"Name: {name}")

# std1 = student("Hamza","Afzal","001") 
# std2 = student("Ali","Abc","002")
# std3 = student("Ahmed","Absa","003")


# std1.print_std()
# std2.print_std()

class animal:
    def __init__(self):
        self.legs = 0
        self.eyes = 2
        self.tail = False
    def sound(self):
        print("animal sound")
    def eating(self):
        print("animal is eating")

class dog(animal):
    def sound(self):
        print("dog is barking")
    

class cat(animal):
    pass

my_dog1 = dog()
my_dog1.sound()

#overriding
#overloading = same methods in a same function