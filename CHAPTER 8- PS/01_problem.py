a = int(input("Enter your number: "))
b = int(input("Enter your number: "))
c = int(input("Enter your number: "))


def greatest():
    if(a>b and a>c):
        print(f"The greatest number is a = {a}")
    elif(b>a and b>c):
        print(f"The greatest number is a = {b}")
    elif(c>a and c>b):
        print(f"The greatest number is a = {c}") 
    else:
        print("no one is greatest")

greatest()