def main():
    n=int(input("N: "))
    f(n)

def f(y):
    if y<=0:
        return 
    print("Anand")
    f(y-1)

main()
