from typing import List
class Solution:
    def contains_duplicate(self, nums: List[int]) -> bool:
        return len(nums) != len(set(nums))
    def is_valid(self, nums, exp_res):
        act_res = self.contains_duplicate(nums)
        if act_res == exp_res:
            print(f"success for n: {nums}")
        else:
            print(f"Failed for n: {nums} and act_res: {act_res} and exp_res: {exp_res}")

obj = Solution()
obj.is_valid([1,2,3,1], True)
obj.is_valid([1,2,3,4], False)
obj.is_valid([1,1,1,3,3,4,3,2,4,2], True)
