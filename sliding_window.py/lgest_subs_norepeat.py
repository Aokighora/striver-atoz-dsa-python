import numpy as np 
def main():
    a="abcffjfkfk"
    print(f(a))

# def f(d):
#     n=len(d)
#     for i in range(n):
#         sub=""
#         for j in range(i,n):
#             sub+=d[j]
#             print(sub)

def f(d):
    n=len(d)
    ml=0
    bl=0
    br=0
    for i in range(n):
        h=[0]*256
        for j in range(i,n):
            if h[ord(d[j])]==1:
                break
            cl=j-i+1
            if cl>ml:
                ml=cl
                bl=i
                br=j
            h[ord(d[j])]=1

    return d[bl:br+1]

main()

