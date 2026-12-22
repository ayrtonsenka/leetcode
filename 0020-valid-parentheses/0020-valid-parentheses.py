class Solution:
    def isValid(self, s: str) -> bool:
        stek = []
        parovi = {
            ')':'(',
            ']':'[',
            '}':'{'
        }

        for char in s:
            if char in parovi:
                if not stek or stek[-1] != parovi[char] :
                    return False
                stek.pop()
            else:
                stek.append(char)
        return not stek