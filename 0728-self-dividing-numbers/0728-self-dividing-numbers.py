class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> list[int]:
        rez = []
        for i in range(left, right+1):
            broj = i
            prolazi = True

            while broj > 0:
                c = broj % 10
                if c == 0 or i % c != 0:
                    prolazi = False
                    break
                broj //= 10
            
            if prolazi:
                rez.append(i)
        return rez