class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        rez = set()
        nums1 = set(nums1)

        for i in nums2:
            if i in nums1:
                rez.add(i)
        return list(rez)
