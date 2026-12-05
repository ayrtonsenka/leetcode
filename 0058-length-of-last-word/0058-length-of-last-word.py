class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        res = s.split()
        l = []
        for i in res:
            if len(i) != 0:
                l.append(i)
        return len(l[-1])