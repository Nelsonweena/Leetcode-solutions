class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max1 = 0
        max2 = 0
        zcount = 0

        for i in range(len(nums)):
            x = nums[i]
            if x == 0:
                zcount += 1
                if zcount >= 2:
                    # If there are 2+ zeroes, at least one zero must remain in any 3-element pick
                    # Wait: only if len(nums) - zcount < 2! So we just skip zeroes.
                    continue
                continue
            
            ax = abs(x)
            if ax > max1:
                max2 = max1
                max1 = ax
            elif ax > max2:
                max2 = ax
                
        return max1 * max2 * 10**5