class Solution:
    def reverseWords(self, s: str) -> str:
        
        return " ".join(rec[::-1] for rec in s.split(" "))