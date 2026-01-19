#Input Row : 5
'''
            *
          *   *
        *   *   *
      *   *   *   *
    *   *   *   *   *
      *   *   *   *
        *   *   *
          *   *
            *

'''

def Display(iRow):
      
    for i in range(1,iRow,1):
        print(" "* (iRow-i), end="")
        print("* "*i)
    
    for i in range(iRow,0,-1):
        print(" "* (iRow-i), end="")
        print("* "*i)
            
    
        
def main():
    print("Enter no of Rows :")
    iVal1 = int(input())


    Display(iVal1)

if __name__ == '__main__':
    main()