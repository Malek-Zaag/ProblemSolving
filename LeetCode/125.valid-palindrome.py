#
# @lc app=leetcode id=125 lang=python3
#
# [125] Valid Palindrome
#
# @lc code=start
import string 
class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join([i for i in s if i in string.ascii_letters or i in string.digits]).lower()
        return s == s[::-1]      
        
# @lc code=end

sol = Solution()
print(sol.isPalindrome("A man, a plan, a canal: Panama"))
print(sol.isPalindrome("race a car"))
print(sol.isPalindrome(" "))