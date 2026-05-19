# class calculate:
#     def __init__(self,numbers:str):
        
#         pass

#     def __str__(self):
#         return"This is the object of the class"
#     def __repr__(self):
#         return"This is the object of class"
#     def __add__(self,other):
#         new_list = self.numbers
#         new_list.extend(other.numbers)
#         return new_list
#     def __sub__(self, other):
#         # set1 = set(self.numbers)
#         # set2 = set(other.numbers)
#         # return list(set1.union(set2)- set1.intersection(set2))

# cal = calculate([3,6])
# cal1 = calculate([4,6])
# print(cal - cal1)

#Cart task
class cart:
    def __init__(self):
        self.items = []
        self.bill = 0
     
    def __iadd__(self,other):
        self.items.append(other)
        self.bill += other["price"]*other["qty"]

        

    def __isub__(self,other):
        pass





        


mycart = cart()
mycart += {"name":"","price":0,"qty":0}
mycart -= {"name":"","price":0,"qty":0}
print(mycart)



