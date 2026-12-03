def main():
    lcm()

def gcd(n,m):
    if m==0:
        return n
    return gcd(m,n%m)

def lcm():
    m=int(input("No.1: "))
    n=int(input("No.2: "))
    print((m*n)/gcd(n,m))

main()