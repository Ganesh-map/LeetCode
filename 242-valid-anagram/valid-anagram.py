class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        sorted_a = sorted(s)
        sorted_b = sorted(t)

        if sorted_a == sorted_b:
            return True
        return False