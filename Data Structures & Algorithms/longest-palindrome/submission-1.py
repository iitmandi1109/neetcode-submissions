from collections import Counter
class Solution:
    def longestPalindrome(self, s: str) -> int:
        c = Counter(s)
        ans = 0

        for value in c.values():
            ans += (value // 2) * 2

            if value % 2 == 1:
                ans = ans  # Odd frequency: retain one for the middle

        if ans < len(s):
            ans += 1

        return ans

            
            


        