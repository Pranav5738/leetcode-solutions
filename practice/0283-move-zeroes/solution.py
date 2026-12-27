# Move Zeroes - Easy
# Practice solution (not a verified LeetCode submission)
# Time: O(n), Space: O(1)

class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        # Compact nonzero values in order, then clear the remaining slots.
        write = 0
        for value in nums:
            if value != 0:
                nums[write] = value
                write += 1

        for index in range(write, len(nums)):
            nums[index] = 0
