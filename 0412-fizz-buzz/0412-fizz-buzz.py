class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
        resenje = []
        for i in range(1, n+1):
            if i % 15 == 0:
                resenje.append("FizzBuzz")
            elif i % 5 == 0:
                resenje.append("Buzz")
            elif i % 3 ==0 :
                resenje.append("Fizz")
            else:
                resenje.append(str(i))

        return resenje