def CheckEvenDigit(iNo):
    iCount = 0
    iDigit = 0

    while(iNo != 0):
        iDigit = iNo % 10
        if(iDigit % 2 == 0):
            iCount = iCount + 1
        iNo = iNo // 10

    return iCount

def main():
    print("Enter Number :")
    iVal = int(input())

    iRet = 0
    iRet = CheckEvenDigit(iVal)

    print(f"Number of Even Digit in {iVal} are : {iRet}")

if __name__ == '__main__':
    main()
        