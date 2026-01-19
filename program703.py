
class Node:
    def __init__(self,No):
          self.data = No
          self.next = None
####################################################################
class SinglyLL:
    def __init__(self):
        self.first = None
        self.iCount = 0
####################################################################
    def InsertFirst(self,No):
        newn = Node(No)

        if(self.first == None):
            self.first = newn
        else:
            newn.next = self.first
            self.first = newn

        self.iCount = self.iCount + 1

####################################################################
    def InsertLast(self,No):
        newn = Node(No)

        if(self.first == None):
            self.first = newn
        else:
            temp = self.first
            while(temp.next != None):
                temp = temp.next

            temp.next = newn    

        self.iCount = self.iCount + 1

####################################################################
    def DeleteLast(self):
        if(self.first == None):
            return
        elif(self.first.next == None):
            del self.first
            self.first = None
        else:
            temp = self.first

            while(temp.next.next != None):
                temp = temp.next

        self.iCount = self.iCount - 1
####################################################################

    def DeleteFirst(self):
        if(self.first == None):
            return
        else:
            temp = self.first
            self.first = self.first.next
            del temp

            self.iCount = self.iCount - 1

####################################################################
    def Display(self):
        temp = self.first

        while(temp != None):
            print(f"| {temp.data} | ->", end="")
            temp = temp.next

        print("None")

####################################################################
    def Count(self):
        return self.iCount

####################################################################
    def InsertAtPos(self,No,Pos):
        if(Pos < 1 or Pos > self.iCount+1):
            print("Invalid Position")
            return
        
        if(Pos == 1):
            self.InsertFirst(No)

        elif(Pos == self.iCount+1):
            self.InsertLast(No)

        else:
            newn = Node(No)

            temp = self.first

            for i in range(1,Pos-1,1):
                temp = temp.next

            newn.next = temp.next
            temp.next = newn

            self.iCount = self.iCount+1

####################################################################

    def DeleteAtPos(self,Pos):
        if(Pos < 1 or Pos > self.iCount):
            print("Invalid Position")
            return
        
        if(Pos == 1):
            self.DeleteFirst()

        elif(Pos == self.iCount):
            self.DeleteLast()

        else:
            
            temp = self.first

            for i in range(1,Pos-1,1):
                temp = temp.next

            target = temp.next

            temp.next = target.next
            del target

            
          

            self.iCount = self.iCount-1

####################################################################

def main():
    print("Demonstarate of Singly Linear Linked List")

    sobj = SinglyLL()

    sobj.InsertFirst(51)
    sobj.InsertFirst(21)
    sobj.InsertFirst(11)

    sobj.InsertLast(101)
    sobj.InsertLast(111)
    sobj.InsertLast(121)

    sobj.Display()

    iRet = sobj.Count()
    print(f"no of nodes are : {iRet}")

    sobj.InsertAtPos(105,5)

    sobj.Display()

    iRet = sobj.Count()
    print(f"no of nodes are : {iRet}")

    sobj.DeleteAtPos(5)

    sobj.Display()

    iRet = sobj.Count()
    print(f"no of nodes are : {iRet}")




if __name__ == "__main__":
    main()