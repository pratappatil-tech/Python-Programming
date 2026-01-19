def SumFactor(iNo):
    iSum = 0

    print(f"Factors of {iNo} are : ")
    for i in range(1,(iNo//2)+1):
        if(iNo % i == 0):
            iSum += i

    return iSum

def main():
    print("Enter Number :")
    iVal = int(input())

    iRet = 0
    iRet = SumFactor(iVal)

    print(f"Summation of Factor of {iVal} is {iRet}")

if __name__ == '__main__':
    main()
        