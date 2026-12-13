class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        lista = sorted(set(nums), reverse = True)

        if len(lista) < 3:
            return lista[0]
        else:
            return lista[2]