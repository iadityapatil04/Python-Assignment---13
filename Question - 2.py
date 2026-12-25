def CircleArea(Radius):
    PI = 3.14
    Result = 0
    Result = PI * Radius * Radius
    return Result


def main():
    Radius = float(input("Enter radius :"))

    Ans = CircleArea(Radius)
    print("Area of circle is :",Ans)

if __name__ == "__main__":
    main()