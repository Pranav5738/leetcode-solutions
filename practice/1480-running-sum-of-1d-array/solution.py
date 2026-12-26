# Running Sum of 1d Array - Easy
# Practice solution (not a verified LeetCode submission)
# Time: O(n), Space: O(1)

class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        for i in range(1, len(nums)):
            nums[i] += nums[i - 1]
        return nums
