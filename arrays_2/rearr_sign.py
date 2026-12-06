import numpy as np
def main():
    print(rearr())
    # print(rearra())

def rearr():
    d=np.array([-5, -2,0, -1,5,4])
    pos=[]
    neg=[]
    for i in range(len(d)):
        if d[i]>=0:
            pos.append(int(d[i]))
        else:
            neg.append(int(d[i]))

    x=min(len(pos),len(neg))

    for i in range(2*x):
        if i%2==0:
            d[i]=pos[i//2]
        else:
            d[i]=neg[i//2]
    for i in range(2*x,len(d)):
        if len(pos)>len(neg):
            d[i]=pos[x]
            x+=1

        else:
            d[i]=neg[x]
            x+=1
    return d

# def rearra():
#     pos=0
#     neg=1
#     d=np.array([2,4,5,-1,-3,-4])
#     n=np.zeros(len(d),int)
#     for i in range(len(d)):
#         if d[i]<0:
#             n[neg]=d[i]
#             neg+=2
#         else:
#             n[pos]=d[i]
#             pos+=2
#     return n

main()