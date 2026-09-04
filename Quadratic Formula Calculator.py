import math 
game = True 

print('Quadratic Formula Calculator')
print("------------------------")

print("Enter the A  value: ")
a= input()
a=int(a)

print("Enter the B  value: ")
b= input()
b=int(b)

print("Enter the C  value: ")
c= input()
c=int(c)
    

bb=b*b
bb=int(bb)

fourac = 4*a*c
fourac=int(fourac)

value1= bb-fourac 
value1 = int(value1)
if value1 < 0:
    print("Cannot not compute")
    exit()

value2= math.sqrt(value1)
value2 = int(value2)

value3= -1*b
value3 = int(value3)

value4 = value3 + value2 
value4 = int(value4)

value5 = value4/2
answer1 = value5
print("Soulution 1:")
print(answer1)


bb=b*b
bb=int(bb)

fourac = 4*a*c
fourac=int(fourac)

value1= bb-fourac 
value1 = int(value1)
if value1 < 0:
    print("Cannot not compute")
    exit()

value2= math.sqrt(value1)
value2 = int(value2)

value3= -1*b
value3 = int(value3)

value4 = value3 - value2 
value4 = int(value4)

value5 = value4/2
answer2 = value5
print("Soulution 2:")
print(answer2)

print('Do you want to continue?')
print('Answer yes or no:')
answer = input().lower()
if answer == "yes":
    print('Quadratic Formula Calculator')
    print("------------------------")

    print("Enter the A  value: ")
    a= input()
    a=int(a)

    print("Enter the B  value: ")
    b= input()
    b=int(b)

    print("Enter the C  value: ")
    c= input()
    c=int(c)
        

    bb=b*b
    bb=int(bb)

    fourac = 4*a*c
    fourac=int(fourac)

    value1= bb-fourac 
    value1 = int(value1)

    value2= math.sqrt(value1)
    value2 = int(value2)

    value3= -1*b
    value3 = int(value3)

    value4 = value3 + value2 
    value4 = int(value4)

    value5 = value4/2
    answer1 = value5
    print("Soulution 1:")
    print(answer1)


    bb=b*b
    bb=int(bb)

    fourac = 4*a*c
    fourac=int(fourac)

    value1= bb-fourac 
    value1 = int(value1)

    value2= math.sqrt(value1)
    value2 = int(value2)

    value3= -1*b
    value3 = int(value3)

    value4 = value3 - value2 
    value4 = int(value4)

    value5 = value4/2
    answer2 = value5
    print("Soulution 2:")
    print(answer2)

if answer == "no":
    exit()