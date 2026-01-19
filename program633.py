def SumPerfect(iNo):
    iSum = 0

    print(f"Factors of {iNo} are : ")
    for i in range(1,(iNo//2)+1):
        if(iNo % i == 0):
            iSum += i

    if(iSum == iNo):
        return True
    else:
        return False

def main():
    print("Enter Number :")
    iVal = int(input())

    bRet = False
    bRet = SumPerfect(iVal)

    if(bRet == True):
        print(f"{iVal} is Perfect No")
    else:
        print(f"{iVal} is not Perfect No")
        

if __name__ == '__main__':
    main()
        