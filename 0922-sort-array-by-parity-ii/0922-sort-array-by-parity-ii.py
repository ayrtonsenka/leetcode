class Solution:
    def sortArrayByParityII(self, nums: list[int]) -> list[int]:
        rez = [0] * len(nums)

        paran = 0
        neparan = 1

        for i in nums:
            if i % 2 == 0:
                rez[paran] = i
                paran += 2
            else:
                rez[neparan] = i
                neparan += 2
        return rez