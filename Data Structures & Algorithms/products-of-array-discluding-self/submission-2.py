class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        before = [1] * n
        after = [1] * n
        for start in range(n):
            end = len(nums) - start - 1
            if start == 0:
                continue
            else:
                before[start] = before[start - 1] * nums[start - 1]
                after[end] = after[end + 1] * nums[end + 1]

        for i in range(n):
            before[i] *= after[i]

        return before        