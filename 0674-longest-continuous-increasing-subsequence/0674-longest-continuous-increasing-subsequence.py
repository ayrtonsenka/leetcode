class Solution:
    def findLengthOfLCIS(self, nums: list[int]) -> int:
        najduzi = 1
        curr = 1 

        for i in range(1, len(nums)):
            if nums[i] > nums[i-1]:
                curr += 1
            else:
                curr = 1
            
            najduzi = max(najduzi, curr)
        return najduzi