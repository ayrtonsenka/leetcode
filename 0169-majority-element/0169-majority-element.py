class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        jedan = []
        for i in nums:
            if i not in jedan:
                jedan.append(i)

        cnt = 0
        najveci = jedan[0]
        for i in jedan:
            if nums.count(i) > cnt:
                cnt = nums.count(i)
                najveci = i
        return najveci