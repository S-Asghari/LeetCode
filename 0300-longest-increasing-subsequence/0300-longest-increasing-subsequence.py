class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        # -------------------
        # TIME LIMIT EXCEEDED
        # -------------------
        # stack = []
        
        # def calculateLIS(i):
        #     nonlocal stack

        #     if i == len(nums):
        #         return len(stack)
            
        #     if (not stack) or (stack and nums[i] > stack[-1]):
        #         stack.append(nums[i])
        #         return calculateLIS(i + 1)
        #     else:
        #         stack_backup = stack[:]
        #         l1 = calculateLIS(i + 1)
        #         stack = stack_backup
        #         while stack and stack[-1] >= nums[i]:
        #             stack.pop()
        #         stack.append(nums[i])
        #         l2 = calculateLIS(i + 1)
        #         stack = stack_backup
        #         return max(l1, l2)
            
        # return calculateLIS(0)

        # -------------------
        # NeetCode's solution
        # -------------------
        n = len(nums)
        if n == 1:
            return 1
        LIS = [1 for _ in range(n)]
        for i in range(n-2, -1, -1):
            for j in range(i+1, n):
                if nums[i] < nums[j]:
                    LIS[i] = max(LIS[i], 1 + LIS[j])
        
        return max(LIS)