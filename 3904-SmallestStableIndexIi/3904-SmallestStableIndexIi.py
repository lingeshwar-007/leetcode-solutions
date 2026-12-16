# Last updated: 12/16/2026, 11:29:30 AM
class Solution:
    def firstStableIndex(self, nums: list[int], k: int) -> int:
        n = len(nums)
        ansIdx = 0            
        globalMax = float('-inf') 
        ansMax = float('-inf') 
        for i in range(n):
            globalMax = max(globalMax, nums[i])
            if i == ansIdx:
                ansMax = max(ansMax, nums[i])
            if nums[i] < ansMax - k:
                ansIdx = i + 1
                ansMax = globalMax
        return ansIdx if ansIdx < n else -1