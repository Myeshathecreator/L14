def add (p,q):
    return p+q
def sub (p,q):
    return p-q
def multiply (p,q):
    return p*q
def div (p,q):
    return p/q  

while True:
    print("Please select the operation: \na. Add \nb. Subtract \nc. Multiply \nd. Divide ")  

    ch=input('Please enter choice (a/b/c/d): ')

    num_1=int(input("Please enter the first number: "))
    num_2=int(input("Please enter the second number: "))

    if ch=='a':
        print (f"{num_1} + {num_2} = {add(num_1,num_2)}")
    elif ch=='b':
        print (f"{num_1} - {num_2} = {sub(num_1,num_2)}")
    elif ch=='c':
        print (f"{num_1} X {num_2} = {multiply(num_1,num_2)}")
    elif ch=='d':
        print (f"{num_1} ÷ {num_2} = {div(num_1,num_2)}")
    else:  
        print("This is invalid input!")  
        
    
        

        
    


    
