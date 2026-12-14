class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        brojac = Counter(nums1)
        resenje = []

        for i in nums2:
            if brojac[i] > 0:
                resenje.append(i)
                brojac[i] -= 1
        
        return resenje