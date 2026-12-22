class Solution:
    def isPalindrome(self, s: str) -> bool:
        l = 0
        d = len(s) - 1

        while l <= d:
            while l < d and not s[l].isalnum():
                l+=1
            while l < d and not s[d].isalnum():
                d-=1
            if s[l].lower() != s[d].lower():
                return False
            l+=1
            d-=1
        return True