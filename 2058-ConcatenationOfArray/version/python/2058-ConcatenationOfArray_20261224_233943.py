# Last updated: 12/24/2026, 11:39:43 PM
class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        size = len(nums)
        for i in range(0,size,1):
            nums.append(nums[i])
        return nums
        
            