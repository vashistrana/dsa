class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        n = len(nums)
        if n < k:
            return 0.0

        window_sum = sum(nums[:k])
        max_sum = window_sum
        low = 0

        for high in range(k, n):
            window_sum = window_sum + nums[high] - nums[low]
            low += 1
            max_sum = max(max_sum, window_sum)

        return max_sum / k
