def main():
    GCD()

# def gcd(n,m):
#     if(m==0):
#         return n
#     g =gcd(m,n%m)
#     return g

def gcd1(n,m):

    while(m!=0):
        a = m
        m = n%m
        n = a
    return n

        

def GCD():
    m=int(input("No.1: "))
    n=int(input("No.2: "))
    print(gcd1(n,m))

main()
    

