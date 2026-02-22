n = int(input("enter the number : "))

def pattern(n):
    if(n==0):
        return
    print("*" * n)
    pattern(n-1)

pattern(n)

