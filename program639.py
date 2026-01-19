def main():
    print("Enter the number of element : ")
    iLength = int(input())

    Arr = []

    print("Please nter the element : ")

    for i in range(1,iLength+1):
        no = int (input())
        Arr.append(no)

    print(Arr)

if __name__ == '__main__':
    main()