class Demo:
{
      public:
      int No1;
      int No2;

      Demo(int A=0,int B=0)
      {    
            cout<<"INSIDE CONSTRUCTOR"
            this->No1 = A
            this->No2 = B
      }

      ~Demo()
      {       
            cout<<"Inside Distructor"
      }

      void Display()
      {   
            cout<<"Value of No1 is : ",this->No1
            cout<<"Value of No2 is : ",this->No2
      }
};        
def main():
      print("INside Main")
      
      obj1 = Demo()
      obj2 = Demo()

      obj1.Display()
      obj2.Display()

      print("End of Main")


if __name__ == '__main__':
    main()