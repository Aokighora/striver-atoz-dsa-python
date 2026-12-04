def main():
    n=int(input())
    arr=list(map(int,input().split()))
    target=int(input())

    result=two_sum(arr,target)
    print(result)

def two_sum(arr,target):
    index=[]
    for i in range(len(arr)):
        index.append((arr[i],i))

    index.sort()

    left=0
    right=len(arr)-1
    while left<right:
        csum=index[left][0]+index[right][0]

        if csum==target:
            return [index[left][1],index[right][1]]
        elif csum<target:
            left+=1
        else:
            right-=1

    return [-1,-1]
main()