checkeven=lambda no:  (no%2==0)

def main():
    no1=int(input("enter  no :"))

    res=checkeven(no1)
    if(res==True):
        print("Number is Even")
    else:
        print("Number is Odd")

if __name__=="__main__":
    main()

'''
Output
enter  no 4
Number is Even

'''