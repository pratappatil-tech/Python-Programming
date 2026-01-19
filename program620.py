def Display(NO):
    i = 1

    while(i <= NO):
        print("*",end="\t")
        i = i + 1
    
    print("")

def main():

    print("Enter Number")
    val = int(input())

    Display(val)

main()