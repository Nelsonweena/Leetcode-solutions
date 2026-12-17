class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        left = [1] * n
        right = [1] * n

        # Longest arithmetic subarray ending at i
        for i in range(1, n):
            if i == 1 or nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2

        # Longest arithmetic subarray starting at i
        for i in range(n - 2, -1, -1):
            if i == n - 2 or nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2

        ans = max(max(left), max(right))

        # Try replacing each element
        for i in range(n):

            # Extend from the left
            if i >= 2:
                ans = max(ans, left[i - 1] + 1)

            # Extend from the right
            if i + 2 < n:
                ans = max(ans, right[i + 1] + 1)

            # Connect both sides through the replaced element
            if 0 < i < n - 1:
                total = nums[i + 1] - nums[i - 1]

                if total % 2 == 0:
                    d = total // 2

                    l = 1
                    r = 1

                    if i >= 2 and nums[i - 1] - nums[i - 2] == d:
                        l = left[i - 1]

                    if i + 2 < n and nums[i + 2] - nums[i + 1] == d:
                        r = right[i + 1]

                    ans = max(ans, l + 1 + r)

        return min(ans, n)
