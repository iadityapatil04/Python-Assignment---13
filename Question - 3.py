def chkPerfect(No):
    if(No <= 0):
        return False
    Sum = 0
    for i in range(1,No):
        if(No % i == 0):
            Sum = Sum + i

    if(Sum == No):
        return True
    else:
        return False
    

def main():
    Value = int(input("Enter number :"))
    Result = chkPerfect(Value)

    if(Result == True):
        print("perfect number: ")

    else:
        print("Not Perfect Number: ")



if __name__ == "__main__":
    main()