#Input 4
# -4   -3   -2   -1   

def Display(iNo):
    for i in range(-iNo, 0, 1):
        print(i,end="\t")

    for i in range(0,iNo+1,1):
        print(i,end="\t")


        
def main():
    print("Enter the Value")
    iVal = int(input())

    Display(iVal)

if __name__ == '__main__':
    main()