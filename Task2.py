def Calc():
    print("1.Add")
    print("2.Multiply")
    print("3.Factorial")
    choice=int(input("Enter choice:"))
    n=input("Enter numbers:").split()
    if choice==1:
        print("Result:", add(*n))
    elif choice==2:
        print("Result:", mul(*n))
    elif choice==3:
        print("Result:", fact(n))
    else:
        print("Invalid choice")

def add(*args):
    return sum(map(int, args))

def mul(*args):
    args=list(map(int, args))
    result=1
    for i in args:
        result*=i
    if i==0:
        return 0
    return result

def fact(n):
    n = int(n[0])
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

Calc()