from typing import  List
from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict = defaultdict(list)
        for str in strs:
            sorted_str = "".join(sorted(str))
            dict[sorted_str].append(str)
        return list(dict.values())

    def groupAnagrams1(self, strs: List[str]) -> List[List[str]]:
        dict = defaultdict(list)
        for str in strs:
            counter = [0]*26
            for char in str:
                ind = ord(char) - ord('a')
                counter[ind] += 1
            dict[tuple(counter)].append(str)
        return list(dict.values())

    def validateRes(self, strs, exp_res):
        act_res = obj.groupAnagrams1(strs)

        if exp_res == act_res:
            print(f"success: strs: {strs}")
        else:
            print(f"Failed: strs: {strs} exp_res: {exp_res} and act_res: {act_res}" )


obj = Solution()
obj.validateRes(["eat","tea","tan","ate","nat","bat"], [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']])
obj.validateRes([""], [[""]])
obj.validateRes(["a"], [["a"]])
