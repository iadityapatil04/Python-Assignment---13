def DisplayBinary(No):
    if(No == 0):
        print("Binary equivalent is : 0")
        return

    Binary = ""
    while(No > 0):
        Rem = No % 2
        Binary = str(Rem) + Binary
        No = No // 2

    print("Binary equivalent is :", Binary)

def main():
    Value = int(input("Enter number : "))
    DisplayBinary(Value)

if __name__ == "__main__":
    main()