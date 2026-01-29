from typing import List
from comparision_module import compare
class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        left=0
        max_avg=float('-inf')
        window_sum =0
        for right, num in enumerate(nums):
            window_sum  += num
            diff = right-left+1
            if diff == k:
                max_avg = max(max_avg, window_sum /diff)
                window_sum  -= nums[left]
                left = left + 1
        return 0 if max_avg == float('-inf') else max_avg
#TC-1
solution = Solution()
res=solution.findMaxAverage([1,12,-5,-6,50,3], 4)
compare(res, 12.75000)
#TC-2
solution = Solution()
res=solution.findMaxAverage([5], 1)
compare(res, 5.0)
#TC-3
solution = Solution()
res=solution.findMaxAverage([], 1)
compare(res, 0)
#TC-4
solution = Solution()
res=solution.findMaxAverage([1,2], 1)
compare(res, 2)
#TC-5
solution = Solution()
res=solution.findMaxAverage([1,2], 3)
compare(res, 0)
#TC-6
solution = Solution()
res=solution.findMaxAverage([1,2,3], 3)
compare(res, 2)
#TC-7
solution = Solution()
res=solution.findMaxAverage([-1], 1)
compare(res, -1)