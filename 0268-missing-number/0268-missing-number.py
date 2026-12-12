class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        l = []
        for i in range(0, len(nums)+1):
            l.append(i)

        for i in l:
            if i not in nums:
                return i