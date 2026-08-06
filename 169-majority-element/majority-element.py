class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        
        if not nums:
            return 0
        
        c = 0
        d = {}

        for i in nums:
            if i in d:
                d[i] += c
                continue
            c = 0
            c = c + 1
            d[i] = c
    
        return max(d, key=d.get)