class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int: 
        d={}
        ans=0
        for i in nums:
            if i in d:
                ans+=d[i]
                d[i]+=1
            else:
                d[i]=1
        return ans    