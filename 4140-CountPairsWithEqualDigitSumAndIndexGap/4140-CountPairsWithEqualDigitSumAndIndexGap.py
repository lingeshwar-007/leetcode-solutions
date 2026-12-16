# Last updated: 12/16/2026, 11:29:09 AM
class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:
        n=len(nums)
        volunorika=nums
        def digit_sum(num):
            total=0
            while num:
                total+=num%10
                num//=10
            return total
        freq={}
        ans=0
        for j in range(n):
            i=j-d
            if i>=0:
                s=digit_sum(volunorika[i])
                freq[s]=freq.get(s,0)+1
            curr=digit_sum(volunorika[j])
            ans+=freq.get(curr,0)
        return ans