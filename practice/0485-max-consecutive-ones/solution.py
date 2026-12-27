# Max Consecutive Ones - Easy
# Practice solution (not a verified LeetCode submission)
# Time: O(n), Space: O(1)

class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        longest = current = 0
        for value in nums:
            if value == 0:
                current = 0
            else:
                current += 1
                if current > longest:
                    longest = current
        return longest
