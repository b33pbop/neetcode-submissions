class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        out = [1] * n
        left = 1
        right = 1
        for i in range(n):
            out[i] *= left
            left *= nums[i]

        for i in range(n):
            j = len(nums) - i - 1
            out[j] *= right
            right *= nums[j]
            
        return out