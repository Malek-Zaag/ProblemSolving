#
# @lc app=leetcode id=67 lang=python3
#
# [67] Add Binary
#

# @lc code=start
class Solution:
    def addBinary(self, a: str, b: str) -> str:
        a_value = self.converter(a)
        b_value = self.converter(b)
        return self.converter2(a_value + b_value)

        
    def converter(self, n: str):
        value = 0
        for i in range(len(n)):
            value += int(n[i]) * 2 ** (len(n) - 1 - i)
        return value

    def converter2(self, n: int):
        if n == 0:
            return "0"
        res = ""
        while (n > 0):
            res += str(n % 2)
            n //= 2
        return res[::-1]

sol = Solution()
sol.addBinary("11","1")
            
# @lc code=end

