from typing import List
class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        visited = {}
        for ind, num in enumerate(nums):
            if num in visited and (ind - visited[num]) <= k:
                return True
            visited[num]=ind
        return False
    def contains_duplicate_by_using_sliding_window(self, nums: List[int], k: int) -> bool:
        seen = set()
        for ind, num in enumerate(nums):
            if num in seen:
                return True;
            seen.add(num)
            if len(seen) > k:
                seen.remove(nums[ind-k])

        return False


    def is_valid(self, nums: List[int], k: int, exp_res:bool):
        act_res = self.contains_duplicate_by_using_sliding_window(nums, k)
        if act_res == exp_res:
            print(f"success for n: {nums}")
        else:
            print(f"Failed for n: {nums} and act_res: {act_res} and exp_res: {exp_res}")

obj = Solution()
obj.is_valid(nums=[1,2,3,1], k=3, exp_res=True)
obj.is_valid(nums=[1,0,1,1], k=1, exp_res=True)
obj.is_valid(nums=[1,2,3,1,2,3], k=2, exp_res=False)
