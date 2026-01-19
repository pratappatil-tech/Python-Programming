def CountSmall(data):
    iCount = 0

    pattern = "aeiouAEIOU"
    for ch in data:
        if(ch <= 'z' and ch >= 'a'):
            iCount += 1

    return iCount

def main():
    print("Enter String")
    str = input()

    iRet = CountSmall(str)

    print(f"Frequency of a in {str} is {iRet}")

if __name__ == '__main__':
    main()