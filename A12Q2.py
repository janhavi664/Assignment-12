def print_factors(num):
    for i in range(1,num+1):
        if num % i ==0:
            print(i,end=" ")
    print()
def main():
    number=int(input("Enter number"))
    print_factors(number)
if __name__=="__main__":
    main()