from collections import defaultdict

class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        n = len(nums)
        nums = [1 if num == 1 else -1 for num in nums]
        
        prefix_sum = defaultdict(list)
        prefix_sum[nums[0]].append(0)

        cur_sum = nums[0] 
        for i in range(1, n):
            cur_sum += nums[i]
            prefix_sum[cur_sum].append(i)
        
        max_len = 0
        for s in prefix_sum:
            if s == 0:
                max_len = max(max_len, prefix_sum[s][-1] + 1)
            elif len(prefix_sum[s]) > 1:
                max_len = max(max_len, prefix_sum[s][-1] - prefix_sum[s][0])
        
        return max_len