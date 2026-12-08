class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Use a mapping of (target - num[i]) : index i
        hashmap = {}
        for i in range(len(nums)):
            diff = target - nums[i]
            idx = hashmap.get(nums[i], -1)
            if idx != -1:
                return [idx, i]
            
            hashmap[diff] = i

        return hashmap
            
