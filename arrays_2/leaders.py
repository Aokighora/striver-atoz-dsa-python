def main():
    print(leaders())
    print(leader())
def leaders():
    d=list(map(int,input().split()))
    n=len(d)
    res=[]
    for i in range(n):
        for j in range(i+1,n):
            if d[j]>=d[i]:
                break
        else:
            res.append(d[i])
    return res

# else: is at +4, matching for j. So Python pairs it with the whole j loop: 
# "run this once, after j finishes with no break."

def leader():
    d=list(map(int,input().split()))
    n=len(d)
    res=[]
    maxi=float('-inf')
    for i in range(n-1,-1,-1):
        if d[i]>maxi:
            maxi=d[i]
            res.append(d[i])
    res.reverse()
    return res
main()