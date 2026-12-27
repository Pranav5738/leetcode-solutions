# Contains Duplicate - Easy
# Practice solution (not a verified LeetCode submission)
# Time: O(n), Space: O(n)

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        # A duplicate reduces the number of distinct values.
        return len(set(nums)) != len(nums)
