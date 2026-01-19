def CountEvenOdd(Brr):
    iEven = 0
    iOdd = 0

    for no in Brr:
        if(no % 2 == 0):
            iEven += 1
        #else:
            #iOdd += 1

    return iEven, len(Brr)-iEven

def main():
    print("Enter the number of element : ")
    iLength = int(input())

    Arr = []

    print("Please nter the element : ")

    for i in range(1,iLength+1):
        no = int (input())
        Arr.append(no)

    iRet = 0
    iRet1, iRet2 = CountEvenOdd(Arr)

    print(f"Number of Even element is : {iRet1} and Odd is {iRet2}")


if __name__ == '__main__':
    main()