class Solution:
    def maximumProduct(self, nums: list[int]) -> int:
        nums = sorted(nums)

        r1 = nums[-1] * nums[-2] * nums[-3]
        r2 = nums[0] * nums[1] * nums[-1]

        return max(r1,r2)
