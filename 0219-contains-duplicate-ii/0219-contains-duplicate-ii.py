class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        zadnji =  {}

        for i,x in enumerate(nums):
            if x in zadnji and i - zadnji[x] <= k:
                return True
            zadnji[x] = i
        return False