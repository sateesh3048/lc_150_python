from comparision_module import compare
from typing import Optional, List
class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        return  0

#Tc-1
solution = Solution()
res = solution.minSubArrayLen(1, [])
compare(res,0)

#Tc-2
solution = Solution()
res = solution.minSubArrayLen(7, [2,3,1,2,4,3])
compare(res,2)

#Tc-3
solution = Solution()
res = solution.minSubArrayLen(4, [1,4,4])
compare(res,1)

#Tc-4
solution = Solution()
res = solution.minSubArrayLen(11, [1,1,1,1,1,1,1,1])
compare(res,0)

#Tc-5
solution = Solution()
res = solution.minSubArrayLen(5, [5])
compare(res,1)

#Tc-6
solution = Solution()
res = solution.minSubArrayLen(11, [5,6])
compare(res,2)

