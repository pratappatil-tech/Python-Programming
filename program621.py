def Display(NO):
    i = 1

    for i in range(1,NO+1):
        print("*",end="\t")
    
    print("")

def main():

    print("Enter Number")
    val = int(input())

    Display(val)

main()