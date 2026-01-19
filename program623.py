def Factorial(NO):
    iFact = 1

    for i in range(1,NO+1):
        iFact = iFact * i
        return iFact
        
    
    print("")

def main():

    print("Enter Number")
    val = int(input())

    iRet = Factorial(val)

    print(f"Addition is : {iRet}")

main()