# Last updated: 12/16/2026, 11:40:09 AM
class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        k%=len(nums)
        nums[:]=nums[-k:]+nums[:-k]
        