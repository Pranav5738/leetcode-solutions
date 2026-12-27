# Missing Number - Easy
# Practice solution (not a verified LeetCode submission)
# Time: O(n), Space: O(1)

class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        # Pair each index with a value. Equal numbers cancel under XOR.
        missing = len(nums)
        for index, value in enumerate(nums):
            missing ^= index ^ value
        return missing
