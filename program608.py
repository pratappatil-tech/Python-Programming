def Addition(No1,No2):
    Sum = 0
    Sum = No1 + No2
    return Sum


def main():
    print("Enter first number")
    val1 = int(input())

    print("Enter second number")
    val2 = int(input())

    Ans = 0
    Ans = Addition(val1,val2)

    print(f"Addition of {val1} & {val2} is {Ans}")

main()