# Last updated: 12/24/2026, 11:36:11 PM
class Solution(object):
    def lengthOfLongestSubstring(self, s):
        #we need to have a has map or i think we need to use a sliding window to complete this problem
            #i was think using a for loop first then we break the loop and return false
        mp = {}
        l = 0
        res = 0

        for r in range(len(s)):
            if s[r] in mp:
               l = max(mp[s[r]] + 1, l)
            mp[s[r]] = r
            res = max (res, r - l + 1 )
        return res
