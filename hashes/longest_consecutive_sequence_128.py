from typing import List
class Solution:
    def longest_consecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        nums.sort()
        longest = current = 1
        for i in range(1, len(nums)):
            if nums[i] == nums[i - 1]:
                continue
            elif nums[i] == nums[i-1]+1:
                current+=1
            else:
                longest = max(longest, current)
                current = 1
        return max(longest, current)
    def is_valid(self, nums: List[int], exp_res:int):
        act_res = self.longest_consecutive(nums)
        if act_res == exp_res:
            print(f"success for n: {nums}")
        else:
            print(f"Failed for n: {nums} and act_res: {act_res} and exp_res: {exp_res}")

obj = Solution()
obj.is_valid(nums=[100,4,200,1,3,2],  exp_res=4)
obj.is_valid(nums=[1,2,3,100,101,102,103,104],  exp_res=5)
obj.is_valid(nums=[0,3,7,2,5,8,4,6,0,1],  exp_res=9)
obj.is_valid(nums=[1,0,1,2],  exp_res=3)
obj.is_valid(nums=[],  exp_res=0)
