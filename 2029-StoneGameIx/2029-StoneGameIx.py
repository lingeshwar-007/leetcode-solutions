# Last updated: 12/16/2026, 11:34:27 AM
class Solution:
    def stoneGameIX(self, stones: List[int]) -> bool:
        f = [0, 0, 0]
        for s in stones:
            f[s % 3] += 1
        if ~f[0] & 1:
            return min(f[1], f[2]) >= 1
        return abs(f[1] - f[2]) >= 3