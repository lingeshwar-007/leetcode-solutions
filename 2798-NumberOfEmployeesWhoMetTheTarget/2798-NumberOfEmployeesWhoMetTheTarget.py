# Last updated: 12/16/2026, 11:33:09 AM
class Solution:
    def numberOfEmployeesWhoMetTarget(self, hours: List[int], target: int) -> int:
        c=0
        for i in hours:
            if target<=i:
                c+=1
        return c