def REverseArray(Brr):
    i = 0
    for i in range(len(Brr)-1,-1,-1):
        print(Brr[i])

def main():
    print("Enter the number of element : ")
    iLength = int(input())

    Arr = []

    print("Please nter the element : ")

    for i in range(1,iLength+1):
        no = int (input())
        Arr.append(no)

    iRet = 0
    REverseArray(Arr)



if __name__ == '__main__':
    main()