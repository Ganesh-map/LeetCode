class Solution:
    def isPalindrome(self, x: int) -> bool:

        if x < 0:
            return False

        y = (str(x))[::-1]
        
        if str(x) == y:
            return True
        else:
            return False