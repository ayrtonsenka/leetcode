class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        slova = list(s)

        for i in range(0, len(slova), 2*k):
            slova[i:i + k] = slova[i:i + k][::-1]

        return "".join(slova)