class Solution:
    def findPoisonedDuration(self, timeSeries: list[int], duration: int) -> int:
        total = 0
        kraj = 0

        for i in timeSeries:
            total += duration - max(0, kraj - i)
            kraj = i + duration
        return total