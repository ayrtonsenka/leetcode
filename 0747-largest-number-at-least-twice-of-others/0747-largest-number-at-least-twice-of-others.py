class Solution:
    def dominantIndex(self, nums: list[int]) -> int:
        niz = sorted(nums)
        if niz[-1] >= 2 * niz[-2]:
            return nums.index(niz[-1])

        return -1