
    
def checkalp(ch):
    ch=ch.lower()
    if ch in ('a','e','i','o','u'):
        print("Vowel")
    else:
        print("Consonant")
def main():
    char=input("Enter charecter") 
    checkalp(char)
main()