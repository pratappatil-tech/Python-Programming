def CheckMax(No1,No2,No3):
    if(No1 > (No2 and No3)):
        return No1
    elif(No2 > (No1 and No3)):
        return No2
    else:
        return No3

def main():
    print("Enter first Number")
    val1 = int(input())

    print("Enter second Number")
    val2 = int(input())

    print("Enter third Number")
    val3 = int(input())

    iRet = CheckMax(val1,val2,val3)

    print(f"{iRet} is Maximum Number")


main()