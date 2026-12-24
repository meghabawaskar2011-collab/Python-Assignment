
def chkGreater(A, B):
    A = int(input("Enter the first value"))
    B = int(input("Enter the second value"))
    
    if A > B:
        print("Greater number is:", A)

    elif B > A:
        print("Greater number is:", B) 

    else:
        print("Both number are equal")

chkGreater(10,20)             

