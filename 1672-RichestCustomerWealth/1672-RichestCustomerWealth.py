# Last updated: 12/16/2026, 11:35:17 AM
class Solution:
    def maximumWealth(self, accounts: List[List[int]]) -> int:
        m=[]
        for i in range(len(accounts)):
            m.append(sum(accounts[i]))
        return max(m) 