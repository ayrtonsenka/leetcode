class Solution:
    def sortArrayByParityII(self, nums: list[int]) -> list[int]:
        l = 1
        for r in range(0, len(nums), 2):
            if nums[r] % 2 == 1:
                while nums[l] % 2 == 1:
                    l += 2
                nums[r], nums[l] = nums[l], nums[r]
        return nums