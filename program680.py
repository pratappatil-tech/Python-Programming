#Input Row : 5 , Column : 4
'''
    $   &   &   &     
        $   &   &  
            $   &
                $

'''

def Display(iRow,iCol):
    
    if(iRow != iCol):
        print("Invalid input")
        return

    for i in range(1,iRow+1,1):
        for j in range (1,iCol+1,1):
            if (i == j):
                print("$",end="\t")
            elif(i > j):       
                print(" ",end="\t")
            else:
                print("&",end="\t")
        print()
    


        
def main():
    print("Enter no of Rows :")
    iVal1 = int(input())

    print("Enter no of Column :")
    iVal2 = int(input())

    Display(iVal1,iVal2)

if __name__ == '__main__':
    main()