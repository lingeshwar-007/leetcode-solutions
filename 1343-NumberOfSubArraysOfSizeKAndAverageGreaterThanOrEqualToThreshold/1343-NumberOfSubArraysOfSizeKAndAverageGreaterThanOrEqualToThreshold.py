# Last updated: 12/16/2026, 11:36:18 AM
class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        c=0
        s=0
        for i in range(k):
            s+=arr[i]
        if (s/k)>=threshold:
            c+=1
        for i in range(k,len(arr)):
            s-=arr[i-k]
            s+=arr[i]
            if (s/k)>=threshold:
                c+=1
        return c