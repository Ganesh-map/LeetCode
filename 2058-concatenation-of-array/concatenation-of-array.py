class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
    
        ans = []    
        for i in range(len(nums)):
            ans.append(nums[i])
            if i == (len(nums) - 1):
                ans = ans + ans
        
        return ans