def Minimum(Brr):
    iMim = Brr[0]

    for no in Brr:
        if(iMim > no):
            iMim = no

    return iMim

def main():
    print("Enter the number of element : ")
    iLength = int(input())

    Arr = []

    print("Please nter the element : ")

    for i in range(1,iLength+1):
        no = int (input())
        Arr.append(no)

    iRet = 0
    iRet = Minimum(Arr)

    print(f"Minimum Number from all element is : {iRet}")


if __name__ == '__main__':
    main()