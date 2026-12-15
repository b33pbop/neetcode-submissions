class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        longest = 0

        for num in num_set:
            # Is it start of sequence
            if num - 1 not in num_set:
                cur = num
                while cur + 1 in num_set:
                    cur += 1

                longest = max(longest, cur + 1 - num)
        
        return longest
