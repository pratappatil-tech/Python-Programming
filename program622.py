def Addition(NO):
    iSum = 0

    for i in range(1,NO+1):
        iSum = iSum + i
        return iSum
        
    
    print("")

def main():

    print("Enter Number")
    val = int(input())

    iRet = Addition(val)

    print(f"Addition is : {iRet}")

main()