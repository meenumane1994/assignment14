checkodd=lambda no:  (no%2!=0)

def main():
    no1=int(input("enter  no :"))

    res=checkodd(no1)
    if(res==True):
        print("Number is Odd")
    else:
        print("Number is even")

if __name__=="__main__":
    main()

'''
Output
enter  no :5
Number is Odd

'''