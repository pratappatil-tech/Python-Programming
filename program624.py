# Input : 721
# 1   2   7

def DisplayDigit(NO):
    iDigit = 0

    while(NO != 0):
        iDigit = NO % 10
        NO = NO // 10
        print(iDigit)
        
    
    print("")

def main():

    print("Enter Number")
    val = int(input())

    DisplayDigit(val)


main()