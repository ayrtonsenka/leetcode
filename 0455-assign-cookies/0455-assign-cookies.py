class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        g.sort()
        s.sort()

        i = 0
        for keks in s:
            if i < len(g) and keks >= g[i]:
                i += 1
        return i