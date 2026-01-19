def REverseArray(Brr):
    i = 0
    Crr = []
    for i in range(len(Brr)-1,-1,-1):
        Crr.append(Brr[i])

    return Crr

def main():
    print("Enter the number of element : ")
    iLength = int(input())

    Arr = []

    print("Please enter the element : ")

    for i in range(1,iLength+1):
        no = int (input())
        Arr.append(no)

    iRet = 0
    Data = REverseArray(Arr)

    print(Data)



if __name__ == '__main__':
    main()