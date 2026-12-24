# Last updated: 12/24/2026, 11:36:15 PM
class Solution(object):
    def twoSum(self, nums, target):
     for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            num1 = nums[i]
            num2 = nums[j]
            if num1 + num2 == target:
                return [i, j] 
        