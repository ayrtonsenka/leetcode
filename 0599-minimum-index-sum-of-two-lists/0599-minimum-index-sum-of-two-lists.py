class Solution:
    def findRestaurant(self, list1: list[str], list2: list[str]) -> list[str]:
        zajednicki = set(list1) & set(list2)

        best = min(list1.index(s) + list2.index(s) for s in zajednicki)

        return[s for s in zajednicki if list1.index(s)+list2.index(s) == best]