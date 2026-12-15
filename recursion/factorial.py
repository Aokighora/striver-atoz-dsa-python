def main():
    n=int(input())
    print(f(n))

def f(x):
    if x==0:
        return 1
    return x*f(x-1)

main()


    