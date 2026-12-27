class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        n = len(nums)
        bd = sum(set(nums))

        duplikat = sum(nums) - bd
        fali = n * (n+1)//2 - bd

        return[duplikat, fali]