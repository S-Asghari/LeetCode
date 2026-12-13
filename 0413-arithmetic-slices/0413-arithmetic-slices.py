class Solution:
    def numberOfArithmeticSlices(self, nums: list[int]) -> int:
        memo = [0] * len(nums)
        
        for i in range(2, len(nums)):
            if nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                memo[i] = memo[i-1] + 1
        
        return sum(memo)