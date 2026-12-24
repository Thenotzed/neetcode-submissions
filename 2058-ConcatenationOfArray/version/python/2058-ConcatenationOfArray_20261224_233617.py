# Last updated: 12/24/2026, 11:36:17 PM
class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        n = []
        for t in nums:
            n.append(t)
            b = n * 2
        return b
            