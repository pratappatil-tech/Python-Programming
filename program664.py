def Replace(data):
    iCount = 0
    i = 0

    for i in range(len(data)):
        if(data[i] == 'a'):
            data[i] = '_' #error
      

def main():
    print("Enter String")
    str = input()

    Replace(str)

    print(f"Updated String is {str}")

if __name__ == '__main__':
    main()