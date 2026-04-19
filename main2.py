#checking if the rhs and lhs is the same 
number = int(input("Enter a number :  "))
def isEvenOdd(n):
    if(n ^ 1 == n + 1):
        return True
    else:
        return False
    
if isEvenOdd(number):
    print("It is an even number .")
else:
    print("It's not an even number .")