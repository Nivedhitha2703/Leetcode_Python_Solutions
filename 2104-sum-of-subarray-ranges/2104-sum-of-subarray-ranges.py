class Solution(object):
    def subArrayRanges(self, nums):
        n = len(nums)
        min_sum = 0
        max_sum = 0

        stack = []

        # Calculate sum of subarray minimums
        for i in range(n + 1):
            while stack and (i == n or nums[stack[-1]] > nums[i]):
                mid = stack.pop()

                left = stack[-1] if stack else -1
                right = i

                min_sum += nums[mid] * (mid - left) * (right - mid)

            stack.append(i)

        stack = []

        # Calculate sum of subarray maximums
        for i in range(n + 1):
            while stack and (i == n or nums[stack[-1]] < nums[i]):
                mid = stack.pop()

                left = stack[-1] if stack else -1
                right = i

                max_sum += nums[mid] * (mid - left) * (right - mid)

            stack.append(i)

        return max_sum - min_sum