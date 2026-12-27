# Running Sum of 1d Array - Easy
# Practice solution (not a verified LeetCode submission)
# Time: O(n), Space: O(1)

class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        total = 0
        for index, value in enumerate(nums):
            total += value
            nums[index] = total
        return nums
