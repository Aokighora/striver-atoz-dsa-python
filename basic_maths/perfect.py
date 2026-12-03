def main():
    perfect()

# def perfect():
#     while True:
#         n=int(input("No.: "))
#         if 1<=n<=5000:
#             if n==1:
#                 print("False")
#             else:
#                 total=0
#                 i=1
#                 while i*i<=n:
#                     if n%i==0:
#                         total+=i
#                         p=n//i
#                         if p!=i and p!=n:
#                             total+=p
#                     i+=1
#                 if total==n:
#                     print("True")
#                 else:
#                     print("False")
#         break
def perfect():
    n = int(input("NO: "))
    i = 1;
    total = 0;
    while(i*i<=n):
        if(n%i==0):
            total+=i
            if(i*i!=n):
                total+= n//i
        i = i+1
    if(total==2*n):
        print("True")
    else:
        print("False");













if __name__=="__main__":
    main()

