#
# @lc app=leetcode id=13 lang=python3
#
# [13] Roman to Integer
#

# @lc code=start
class Solution:
    def romanToInt(self, s: str) -> int:
        myDict= {"I": 1, "V": 5,"X": 10,"L": 50,"C": 100,"D": 500,
                 "M":1000}
        n= len(s)
        res = myDict[s[0]]
        for i in range(1,n):
            if myDict[s[i]] > myDict[s[i-1]]:
                res+= myDict[s[i]] - 2 * myDict[s[i-1]]
            else:
                res+= myDict[s[i]]
        return res
        
# @lc code=end

