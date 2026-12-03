def main():
    div()

def div():
    n=int(input("No.: "))
    d=[]
    i=1
    while i*i<=n:
        a=i
        if n%i==0:
            d.append(a)
            p=n//i
            if p!=i:
                d.append(p)
        i+=1
    print(sorted(d))

main()



