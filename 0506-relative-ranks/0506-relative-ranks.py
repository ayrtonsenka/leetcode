class Solution:
    def findRelativeRanks(self, score: list[int]) -> list[str]:
        medalje = ["Gold Medal", "Silver Medal", "Bronze Medal"]
        redosled = sorted(range(len(score)), key = lambda i: score[i], reverse = True)

        rez = [""] * len(score)

        for mesto, i in enumerate(redosled):
            if mesto < 3:
                rez[i] = medalje[mesto]
            else:
                rez[i] = str(mesto + 1)

        return rez