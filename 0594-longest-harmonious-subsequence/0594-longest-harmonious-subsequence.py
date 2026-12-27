class Solution:
    def findLHS(self, nums: list[int]) -> int:
        brojac = Counter(nums)
        rez = 0

        for i in brojac:
            if i + 1 in brojac:
                rez = max(rez, brojac[i] + brojac[i+1])

        return rez