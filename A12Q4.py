def display_num(num):
    for i in range(1,num+1):
        print(i,end=" ")
    print()
def main():
    number=int(input("enter number"))
    display_num(number)
if __name__ == "__main__":
    main()