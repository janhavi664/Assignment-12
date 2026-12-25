def reverse(num):
    for i in range(num,0,-1):
        print(i,end=" ")
    print()
def main():
    number=int(input("Enter number"))
    reverse(number)
if __name__ == "__main__":
    main()