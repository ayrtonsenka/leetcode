class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        resenje = [1] * (rowIndex+1)
        for i in range(2, rowIndex + 1):
            for j in range(i-1, 0, -1):
                resenje[j] += resenje[j-1]
        return resenje