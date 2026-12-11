#
# @lc app=leetcode id=171 lang=python3
#
# [171] Excel Sheet Column Number
#

# @lc code=start
import string
class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        res=0
        columnTitle=columnTitle.lower()[::-1]
        for i,j in enumerate(columnTitle):
            res+=(string.ascii_letters.index(j) + 1 ) * pow(26,i)
        return res 
# @lc code=end

sol = Solution()
print(sol.titleToNumber("A"))
print(sol.titleToNumber("AB"))
print(sol.titleToNumber("ZY"))
