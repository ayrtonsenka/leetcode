class Solution:
    def fairCandySwap(self, aliceSizes: list[int], bobSizes: list[int]) -> list[int]:
        razlika = (sum(bobSizes) - sum(aliceSizes)) // 2
        bob = set(bobSizes)

        for x in aliceSizes:
            if x + razlika in bob:
                return [x, x + razlika]
        