'''
x = 12
y = 22
print(x,"+",y,"=",x+y, end = ' ')
print(x,"-",y ,x-y, sep= '')
print("multiply", x*y)
print("divide" ,x/y)
print("modulas",x%y)

print(x<y)
print(x>y)
print(x<=y)
print(x>=y)
print(x==y)
print(x!=y)
'''
'''
x = 10
y = 6
#print(x>0 and x<10)
#print(y>0 or x<10)
print(not x>y)
'''
'''
# Task1: convert 120F to C and Kelvin (hint: (32F - 32) * 5/9 = 0C,
#0C + 273.15 = 273.15k)

f = 120
c = (f - 32) * 5/9
k = c + 273.15
print("f:",f,"c:",c,"k:",k)


#Task2: convert 493mm into cm,km,mile (hint: 1cm = 10mm, 1km = 100000 cm and 1 mile = 1.60934km)

mm = 493
cm = mm/10
km = cm/100000
mile = km/1.60934
print("mm:",mm,"cm:",cm,"km:",km,"mile:",mile)

# Task3: convert 38945g into mg ,kg and ounce (hint : 1 ounce = 28.3495g, 1mg = 0.001g)

g = 38945
mg = g/0.001
kg = g/1000
ounce = g/28.3495
print("g:",g,"mg:",mg,"kg:",kg,"ounce",ounce)
'''

userinput =  float(input("Enter the value in f:"))

f = userinput
c = (f - 32) * 5/9
k = c + 273.15
print("f:",f,"c:",c,"k:",k)

userinputmm = float(input("Enter the value in mm:"))

mm = userinput
cm = mm/10
km = cm/100000
mile = km/1.60934
print("mm:",mm,"cm:",cm,"km:",km,"mile:",mile)

userinputg = float(input("Enter the value in g:"))

g = userinput
mg = g/0.001
kg = g/1000
ounce = g/28.3495
print("g:",g,"mg:",mg,"kg:",kg,"ounce",ounce)













