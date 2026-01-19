def Division(No1,No2):
    Ans = 0
    Ans = No1 // No2
    return Ans

def main():
    print("Enter first Number")
    val1 = int(input())

    print("Enter second Number")
    val2 = int(input())

    iRet = Division(val1,val2)

    print(f"Division of {val1} and {val2} is {iRet}")


main()