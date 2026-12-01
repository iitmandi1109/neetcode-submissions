class Solution:
    def largestGoodInteger(self, num: str) -> str:
        ans = ""
        for i in range(len(num)-2):
            a = num[i:i+3]
            if a[0] == a[1] == a[2]:
                if ans == "" or a > ans:
                    ans = a
        return ans
        