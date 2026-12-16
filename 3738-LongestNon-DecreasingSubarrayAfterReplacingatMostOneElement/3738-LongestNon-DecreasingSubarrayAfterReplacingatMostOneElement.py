# Last updated: 12/16/2026, 2:58:20 PM
1class Solution:
2    def longestSubarray(self, nums: List[int]) -> int:
3        n=len(nums)
4        pre,suff=[1]*n,[1]*n         
5        for i in range(1,n):
6            if nums[i]>=nums[i-1]:
7                pre[i]=pre[i-1]+1
8        for i in range(n-2,-1,-1):
9            if nums[i]<=nums[i+1]:
10                suff[i]=suff[i+1]+1
11        ans=min(max(pre)+1,n)
12        for i in range(1,n-1):
13            if nums[i-1]<=nums[i+1]:
14                ans=max(ans,pre[i-1]+1+suff[i+1])
15        return ans