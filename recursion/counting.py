def main():
    m=1
    f(m)

def f(m):
    if m==11:
        return 
    print(m)
    m+=1
    f(m)

main()