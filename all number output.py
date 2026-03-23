def natural_number(n):
    print("Natural Number Series:")
    for i in range(1,n+1):
        print(i, end=" ")
    print()

def even_number(n):
    print("Even Number Series:")
    for i in range(2,n+1,2):
        print(i, end=" ")
    print()
    
def odd_number(n):
    print("Odd Number Series:") 
    for i in range(1,n+1,2):
        print(i, end=" ")
    print()
    
def fibonaci_number(n):
    print("Fibonaci Number Series:")    
    a,b = 0,1
    for i in range(n):
        print(a, end=" ")
        a,b = b,a+b
    print()

natural_number(10)
even_number(10)
odd_number(10)
fibonaci_number(10) 