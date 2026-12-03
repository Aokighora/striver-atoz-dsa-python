def main():
    prime()

def prime():
    n=int(input("no.: "))
    p=0
    for i in range(2,n+1):
        j=2
        flag = 1
        while j*j<=i:
            if i%j==0:
                flag = 0
                break
            j+=1
        p += flag

    print(p)

main()
                
                
