class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        table = {}
        result = set()
        for i in range(len(nums)):
            target = -nums[i]
            for j in range(i + 1, len(nums)):
                diff = target - nums[j]
                k = table.get(nums[j], "")
                if k == "":
                    table[diff] = j
                else:
                    triplet = [nums[i], nums[j], nums[k]]
                    triplet = sorted(triplet)
                    result.add(tuple(triplet))
                    
            table.clear()
        
        return list(result)        