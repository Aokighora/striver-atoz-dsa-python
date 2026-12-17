def main():
    a=int(input())
    print(f(a))

def f(n):
    if 0<=n<=1:
        return n
    return (f(n-1)+f(n-2))

main()
# O(2^n)