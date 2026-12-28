class Solution:
    def sortArrayByParity(self, nums: list[int]) -> list[int]:
        parni = [i for i in nums if i % 2 == 0]
        neparni = [i for i in nums if i % 2 != 0]

        return parni + neparni