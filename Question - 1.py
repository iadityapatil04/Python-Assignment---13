def RectangleArea(Length,Width):
    Result = 0
    Result = Length * Width
    return Result


def main():
    Length = float(input("Enter the Length :"))
    Width = float(input("Enter the Width : "))

    Ans = RectangleArea(Length,Width)
    print("Area of Rectangle is :",Ans)


if __name__ == "__main__":
    main()