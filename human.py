class human:
    hairs = True
    eyes = 2
    ears =  2
    nose = 1
    legs = 2 
    fingers = 10 
    hands = 2
    def gender(self,gender):
        self.gender = gender
    
    


class students(human):
    def __init__(self,roll_no,department):
        self.roll_no = roll_no
        self.department = department
        
print(students.hands)
