class Solution:
    def countPalindromicSubsequence(self, s: str) -> int:
        ans=0
        for ch in set(s):
            first=s.index(ch)
            last=s.rindex(ch)
            if last - first >= 2:

                ans += len(set(s[first + 1:last]))

        return ans