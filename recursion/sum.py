def main():
    n=int(input())
    f(n,0)

def f(i,j):
    if i<1:
        print(j)
        return
    f(i-1,j+i)

main()