class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        brojac = 0
        najbolji = 0

        for i in nums:
            if i == 1:
                brojac += 1
                najbolji = max(najbolji, brojac) #iq200
            else:
                brojac = 0
        
        return najbolji