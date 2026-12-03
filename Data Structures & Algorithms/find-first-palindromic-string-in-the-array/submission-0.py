class Solution:
    def firstPalindrome(self, words: List[str]) -> str:
        for word in words:
            st2=word[::-1]
            if st2==word:
                return word 
        return ""
