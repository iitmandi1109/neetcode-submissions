from collections import Counter
class Solution:
    def findLucky(self, arr: List[int]) -> int:
        c=Counter(arr)
        ans=-1
        for key,value in c.items():
            if key==value:
                ans=max(ans,key)
        return ans

        