def Reverse(iNo):
    iDigit = 0
    iRev = 0

    while(iNo != 0):
        iDigit = iNo % 10
        iRev = iRev * 10 + iDigit
        iNo = iNo // 10

    return iRev

def main():
    print("Enter Number :")
    iVal = int(input())

    iRet = 0
    iRet = Reverse(iVal)

    print(f"Reverse value of {iVal} is {iRet}")

if __name__ == '__main__':
    main()
        