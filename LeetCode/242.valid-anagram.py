#
# @lc app=leetcode id=242 lang=python3
#
# [242] Valid Anagram
#

# @lc code=start
from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sc= Counter(s)
        tc= Counter(t)
        return sc == tc
        
# @lc code=end

sol = Solution()
print(sol.isAnagram("anagram","nagaram"))
print(sol.isAnagram("cat","car"))
