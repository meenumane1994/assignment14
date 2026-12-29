Max=lambda no,no1: no if no>no1 else no1
def main():
    no1=int(input("enter first no "))
    no2=int(input("enter second no "))

    res=Max(no1,no2)
    print("Max  number is",res)

if __name__=="__main__":
    main()

'''
Output
enter first no4
enter second no1
Max  number is 4
'''