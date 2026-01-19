def StrUpr(data):
    iCount = 0
    i = 0
    output = ""

    for ch in data:
        if(ch >= 'a' and ch <= 'z'):
            output = output + chr(ord(ch) - 32)   # ord character into askey, chr askey to character
        else:
            output = output + ch

    return output
      

def main():
    print("Enter String")
    str = input()

    strX = StrUpr(str)

    print(f"Updated String is {strX}")

if __name__ == '__main__':
    main()