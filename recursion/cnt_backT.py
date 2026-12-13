def main():
    n=int(input())
    f(n,n)

def f(i,n):
    if i<1:
        return
    f(i-1,n)
    print(i)

main()


