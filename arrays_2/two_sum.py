def main():
    n=int(input())
    arr=list(map(int,input().split()))
    target=int(input())

    result=two_sum(arr,target)
    print(result)

def two_sum(arr,target):
    seen={}

    for i in range(len(arr)):
        num=arr[i]
        req=target-num

        if req in seen:
            return "yes"
        seen[num]=i
    return "no"
main()
# to return the indices type return[seen[req],i] else [-1,-1]. 