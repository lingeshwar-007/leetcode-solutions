# Last updated: 12/16/2026, 11:42:59 AM
import statistics
class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        n=nums1+nums2
        n.sort()
        return statistics.median(n)