Max_new = lambda no, no1, no2: no if (no > no1 and no > no2) else (no1 if no1 > no2 else no2)

def main():
    no1 = int(input("Enter first no: "))
    no2 = int(input("Enter second no: "))
    no3 = int(input("Enter third no: "))

    res = Max_new(no1, no2, no3)

    print("Maximum number is:", res)

if __name__ == "__main__":
    main()

    ''''
    Output
    Enter first no: 7
Enter second no: 3
Enter third no: 1
Maximum number is: 7
    
    '''