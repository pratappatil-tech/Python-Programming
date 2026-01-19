def CheckEven(No):
    if(No % 2 == 0):
        return True
    else:
        return False

def main():
    print("Enter Number")
    val = int(input())

    bRet = CheckEven(val)

    if(bRet == True):
        print(f"{val} is Even")
    else:
        print(f"{val} is Odd")


main()