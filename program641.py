def Maximum(Brr):
    iMax = Brr[0]

    for no in Brr:
        if(iMax < no):
            iMax = no

    return iMax

def main():
    print("Enter the number of element : ")
    iLength = int(input())

    Arr = []

    print("Please nter the element : ")

    for i in range(1,iLength+1):
        no = int (input())
        Arr.append(no)

    iRet = 0
    iRet = Maximum(Arr)

    print(f"Maximum Number from all element is : {iRet}")


if __name__ == '__main__':
    main()