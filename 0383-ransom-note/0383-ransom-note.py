class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        brojac = Counter(magazine)

        for i in ransomNote:
            if brojac[i] == 0:
                return False
            brojac[i] -= 1
        return True