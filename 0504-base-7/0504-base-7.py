class Solution:
    def convertToBase7(self, num: int) -> str:
        if num == 0:
            return "0"
        
        negativni = num < 0
        num = abs(num)

        cifre = []

        while num > 0:
            cifre.append(str(num % 7))
            num //= 7
        resenje = "".join(reversed(cifre))
        if negativni:
            return "-"+resenje
        else:
            return resenje