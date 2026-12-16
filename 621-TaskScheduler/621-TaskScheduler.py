# Last updated: 12/16/2026, 11:38:29 AM
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count=[0]*26
        total=0
        maxx=0
        freq=0
        for task in tasks:
            idx=ord(task)-65
            count[idx]+=1
            total+=1
            if count[idx]>maxx:
                maxx=count[idx]
        for count in count:
            if count==maxx:
                freq+=1
        return max((n+1)*(maxx-1)+freq,total)