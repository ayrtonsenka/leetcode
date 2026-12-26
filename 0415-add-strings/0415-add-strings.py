class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        i = len(num1) - 1
        j = len(num2) - 1

        carry = 0
        rez = []

        while i >= 0 or j >= 0 or carry:
            a = int(num1[i]) if i >= 0 else 0
            b = int(num2[j]) if j >= 0 else 0

            zbir = a+b+carry
            rez.append(str(zbir % 10))
            carry = zbir // 10
            i -= 1
            j -= 1

        return "".join(reversed(rez))



           