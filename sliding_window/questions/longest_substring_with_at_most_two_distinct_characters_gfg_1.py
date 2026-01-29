# https://www.geeksforgeeks.org/dsa/longest-substring-with-at-most-two-distinct-characters/
from collections import defaultdict
from comparision_module import compare


def long_substring(s):
    max_len = 0
    char_map = defaultdict(int)
    left = 0
    k = 2
    for right, ch in enumerate(s):
        char_map[ch] += 1
        while len(char_map) > k:
            left_ch = s[left]
            if char_map[left_ch] == 1:
                del char_map[left_ch]
            else:
                char_map[left_ch] = char_map[left_ch] - 1
            left += 1
        max_len = max(max_len, right - left + 1)
    return max_len

#TC-1
act_res = long_substring("geeksforgeeks")
compare(act_res, 3)

#TC-2
act_res = long_substring("ccaabbb")
compare(act_res, 5)
