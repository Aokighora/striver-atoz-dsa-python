import numpy as np
def main():
     print(union())

# def union():
#     d1=np.array([-1,3,-5,6,8])
#     d2=np.array([-5,4,7,3,9])
#     return sorted(set(d1) | set(d2))
# TC=O(nlogn)

# TC=O(n1+n2)
# SC=O(n1+n2) just to store not to solve
def union():
     d1=np.sort(np.array([-1,3,-5,7,8]))
     n1=len(d1)
     d2=np.sort(np.array([-5,4,7,3,9]))
     n2=len(d2)
     i=0
     j=0
     ans=[]

     while i<n1 and j<n2:
          if d1[i]<=d2[j]:
               if len(ans)==0 or ans[-1]!=d1[i]:
                    ans.append(int(d1[i]))
               i+=1

          else:
               if len(ans)==0 or ans[-1]!=d2[j]:
                    ans.append(int(d2[j]))
               j+=1 
     while j<n2:
           if len(ans)==0 or ans[-1]!=d2[j]:
               ans.append(int(d2[j]))
           j+=1 

     while i<n1:
          if len(ans)==0 or ans[-1]!=d1[i]:
              ans.append(int(d1[i]))
          i+=1
     return ans

          
main()