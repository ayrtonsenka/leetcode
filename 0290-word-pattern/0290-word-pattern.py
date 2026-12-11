class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        
        reci = s.split()
        
        return (len(pattern) == len(reci) and len(set(pattern)) == len(set(reci)) == len(set(zip(pattern, reci)))) 
