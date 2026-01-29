from typing import List
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_to_idx = {}
        for i, num in enumerate(nums):
            compliment = target-num
            if compliment in nums_to_idx:
                return [nums_to_idx[compliment], i]
            nums_to_idx[num] = i

    def isValid(self, nums: List[int], target: int, exp_res: List[int]):
        act_res = self.twoSum(nums,target)
        if act_res == exp_res:
            print(f"Success: nums:{nums} and target: {target}")
        else:
            print(f"Failed: nums:{nums} and target: {target} actual: {act_res} and expect: {exp_res}")

obj = Solution()
obj.isValid(nums = [2,7,11,15], target = 9, exp_res=[0,1])
obj.isValid(nums = [3,2,4], target = 6, exp_res=[1,2])
obj.isValid(nums = [3,3], target = 6, exp_res=[0,1])