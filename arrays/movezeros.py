import numpy as np
def main():
    print(move())

def move():
    d1=np.array([1,0,3,0,3,6,8,0,9,7,6,0,4,5])
    n1=len(d1)
    j=-1
    for i in range(n1):
        if d1[i]==0:
            j=i
            break
# for i in range(n1):
        # if d1[i]==0:
        #     j=i
        # break
# in this if ist element is non zero then python skips j=i and moves to break but in the actual code that we have written 
# if such a condn is there then [python] skips both the lines inside the if loop 
    if j==-1:
        return d1

    for i in range(j+1,n1):
        if d1[i]!=0:
            d1[j],d1[i]=d1[i],d1[j]
            j+=1
    return d1

main()
