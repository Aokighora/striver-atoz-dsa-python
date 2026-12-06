import numpy as np
def main():
    print(findMissingRepeatingNumbers())
    print(find())
def findMissingRepeatingNumbers():
    nums=np.array([1,1,2,3,4,5,6])
    count={}
    n=len(nums)
    for num in nums:
        count[num]=count.get(num,0)+1
    dup=int()
    missing=int()
    for num in range(1,n+1):
        if count.get(num,0)==2:
            dup=num
        elif count.get(num,0)==0:
            missing=num
    return [dup,missing]


# using XOR method 
def find():
    nums=np.array([1,1,2,3,4,5,6])
    n=len(nums)
    s=0
    sq=0
    for i in nums:
        s+=i
        sq+=i**2
    sn=(n*(n+1))//2
    d=s-sn
    sqn=(n*(n+1)*(2*n+1))//6
    ds=sq-sqn
    sums=ds//d
    dup=(d+sums)//2
    miss=sums-dup  
    return [int(dup),int(miss)]
main()
