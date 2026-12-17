def main():
    a=["car","gun","house","gold","land"]
    n=len(a)
    ds=[]
    print(f(0,ds,a,n))

def f(i,ds,arr,n):
    if i==n:
        print(ds)
        return
    ds.append(arr[i])
    f(i+1,ds,arr,n)

    ds.pop()
    f(i+1,ds,arr,n)

main()
