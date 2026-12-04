class Solution:
    def check(ind,nums2):
        for j in range(ind,len(nums2)):
            if nums2[ind]<nums2[j]:
                ans.append(nums2[j])
                return
        ans.append(-1)
        return
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        ans=[]
        def check(ind,nums2):
            for j in range(ind,len(nums2)):
                if nums2[ind]<nums2[j]:
                    ans.append(nums2[j])
                    return
            ans.append(-1)
            return
        for i in nums1:
            ind=nums2.index(i)
            if ind<len(nums2)-1:
                check(ind,nums2)
            else:
                ans.append(-1)
        return ans