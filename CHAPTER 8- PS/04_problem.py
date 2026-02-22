n = int(input("Enter the number : "))

def sum(n):
    if(n==1 ):
        return 1
    return sum(n-1) + n 

print(f"the sum of first {n} numbers is {sum(n)}")