Divisible=lambda no:  (no%5==0)

def main():
    no1=int(input("enter  no :"))

    res=Divisible(no1)
    if(res==True):
        print("Number is Divisible by 5")
    else:
        print("Number is not Divisible by 5")

if __name__=="__main__":
    main()

'''
Output
enter  no :10
Number is Divisible by 5


'''