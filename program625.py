# Input : 721
# 1   2   7

def DisplayDigit(NO):
    iDigit = 0
    iSum = 0

    while(NO != 0):
        iDigit = NO % 10
        iSum = iSum + iDigit
        NO = NO // 10
    
    return iSum
        
    
    print("")

def main():

    print("Enter Number")
    val = int(input())

    iRet = DisplayDigit(val)

    print(iRet)


main()