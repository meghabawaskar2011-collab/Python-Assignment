def Substraction(No1, No2):
    Result = 0
    Result = No1 - No2
    return Result

def main():
    Value1 = int(input("Enter first number"))
    Value2 = int(input("Enter second number"))

    Sub = Substraction(Value1, Value2)

    print("Substraction is :", Sub)

if __name__=="__main__":
    main()