# Max Consecutive Ones - Easy
# Practice solution (not a verified LeetCode submission)
# Time: O(n), Space: O(1)

class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        count = best = 0
        for num in nums:
            count = count + 1 if num == 1 else 0
            best = max(best, count)
        return best
