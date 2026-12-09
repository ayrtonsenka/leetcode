class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        resenje = [[1]]
        for i in range(1, numRows):
            prethodni = resenje[-1]
            red = [1]

            for j in range(1, i):
                red.append(prethodni[j] + prethodni[j-1])
            red.append(1)
            resenje.append(red)

        return resenje