#
# @lc app=leetcode id=205 lang=python3
#
# [205] Isomorphic Strings
#

# @lc code=start
class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        n,m = len(s),len(t)
        a,b={},{}
        for i,j in zip(s,t):
            print(i,j)
            if i in a: 
                if a[i] == j:
                    continue
                else : 
                    return False
            elif j in b:
                if b[j] == i:
                    continue
                else: return False
            else: 
                a[i] = j
                b[j] = i
        return True
        
        
# @lc code=end

sol = Solution()
print(sol.isIsomorphic("egg","add"))
print(sol.isIsomorphic("f11","b23"))
print(sol.isIsomorphic("paper","title"))