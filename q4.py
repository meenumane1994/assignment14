Min=lambda no,no1: no if no<no1 else no1
def main():
    no1=int(input("enter first no "))
    no2=int(input("enter second no "))

    res=Min(no1,no2)
    print("Min  number is",res)

if __name__=="__main__":
    main()

'''
Output
enter first no 3
enter second no 4
Min  number is 3
'''