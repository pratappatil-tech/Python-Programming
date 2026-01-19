def CheckDivisible(No):
    if((No % 3 == 0) and (No % 5 == 0)):
        return True
    else:
        return False

def main():
    print("Enter Number")
    val = int(input())

    bRet = CheckDivisible(val)

    if(bRet == True):
        print(f"{val} is Divisible by 3 & 5")
    else:
        print(f"{val} is not Divisible by 3 &(or) 5")


main()