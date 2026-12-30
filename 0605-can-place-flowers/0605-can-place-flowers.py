class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        for i in range(len(flowerbed)):
            if flowerbed[i] == 0:
                levo = i == 0 or flowerbed[i - 1] == 0
                desno = i == len(flowerbed) - 1 or flowerbed[i + 1] == 0

                if levo and desno:
                    flowerbed[i] = 1
                    n -= 1

        return n <= 0