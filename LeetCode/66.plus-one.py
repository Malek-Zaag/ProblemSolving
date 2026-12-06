#
# @lc app=leetcode id=66 lang=python3
#
# [66] Plus One
#

# @lc code=start
class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        res=""
        for i in digits:
            res+=str(i)
        res= int(res)
        res+=1
        return [int(i) for i in str(res)]
# @lc code=end


sol = Solution()
print(sol.plusOne([1,2,3]))
print(sol.plusOne([4,3,2,1]))
print(sol.plusOne([9,9,9,9]))
print(sol.plusOne([9]))