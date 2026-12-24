# Last updated: 12/24/2026, 11:37:49 PM
class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        nums.extend(nums)
        return nums
        
            