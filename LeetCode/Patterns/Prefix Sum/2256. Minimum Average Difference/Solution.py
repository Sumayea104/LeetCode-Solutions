class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total_sum = sum(nums)
        left_sum = 0
        min_diff = float("inf")
        best_index = 0

        for i, val in enumerate(nums):
            left_sum += val
            left_avg = left_sum // (i + 1)

            right_count = n - i - 1
            if right_count > 0:
                right_avg = (total_sum - left_sum) // right_count
            else:
                right_avg = 0

            diff = abs(left_avg - right_avg)
            if diff == 0:
                return i

            if diff < min_diff:
                min_diff = diff
                best_index = i

        return best_index