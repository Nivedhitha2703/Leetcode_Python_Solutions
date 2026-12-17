class Solution(object):
    def longestArithmetic(self, nums):
        n = len(nums)

        diff = [nums[i + 1] - nums[i] for i in range(n - 1)]

        left = [1] * (n - 1)
        right = [1] * (n - 1)

        # Consecutive equal differences from left
        for i in range(1, n - 1):
            if diff[i] == diff[i - 1]:
                left[i] = left[i - 1] + 1

        # Consecutive equal differences from right
        for i in range(n - 3, -1, -1):
            if diff[i] == diff[i + 1]:
                right[i] = right[i + 1] + 1

        # Replace one endpoint of an existing arithmetic subarray
        ans = min(n, max(left) + 2)

        # Replace an element in the middle
        for i in range(1, n - 1):

            total = nums[i - 1] + nums[i + 1]

            # Replacement must be an integer
            if total % 2 != 0:
                continue

            d = (nums[i + 1] - nums[i - 1]) // 2

            l = 1
            r = 1

            # Extend towards left
            if i - 2 >= 0 and diff[i - 2] == d:
                l += left[i - 2]

            # Extend towards right
            if i + 1 < n - 1 and diff[i + 1] == d:
                r += right[i + 1]

            ans = max(ans, l + r + 1)

        return min(ans, n)