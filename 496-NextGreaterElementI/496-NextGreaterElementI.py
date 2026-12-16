# Last updated: 12/16/2026, 11:38:47 AM
class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack=[]
        greater={}
        for i in nums2:
            while stack and i>stack[-1]:
                prev=stack.pop()
                greater[prev]=i
            stack.append(i)
        res=[]
        for i in nums1:
            res.append(greater.get(i,-1))
        return res