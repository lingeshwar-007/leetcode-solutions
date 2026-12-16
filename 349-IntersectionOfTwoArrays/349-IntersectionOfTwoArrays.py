# Last updated: 12/16/2026, 11:39:17 AM
class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        s=set(nums1)
        s2=set(nums2)
        return list(s & s2)