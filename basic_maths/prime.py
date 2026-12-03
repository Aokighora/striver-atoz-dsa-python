def main():
    prime()

def prime():
    n=int(input("No.: "))
    i = 2;
    while i*i<=n:
        if(n%i==0):
            print("False")
            return;
        i = i+1
    print("True")

main()