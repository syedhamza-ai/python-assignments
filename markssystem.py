'''
example = [[30,50,60,70,20],
            [30,50,60,70]]
1. Student marks system
-> Store marks of students (rows = students,columns = subjects)
Find:
    1. Average per student
    2. Topper student
'''

marks = [[50,40,30,10,90],
         [32,40,80,20,50],
         [90,40,20,10,50]]
average = []
for i in range(len(marks)):
    total = sum(marks[i])   
    avg = total / len(marks[i])
    average.append(avg)
    print(f"student {i+1} average : {avg}")

max_avg = max(average)
topper_index = average.index(max_avg)

print(f"Topper student: {topper_index+1}")
print(f"Topper average: {max_avg}")
