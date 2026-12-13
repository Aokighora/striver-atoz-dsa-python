def main():
    n=int(input("N: "))
    f(n)

def f(y):
    if y==1:
        print(y)
        return 
    print(y,end=",")
    f(y-1)

main()