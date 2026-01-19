class Demo:
      def __init__(self):
            print("INSIDE CONSTRUCTOR")

      def __del__(self):
            print("Inside Distructor")
        
def main():
      print("INside Main")
      
      obj1 = Demo()
      obj2 = Demo()

      print("End of Main")


if __name__ == '__main__':
    main()