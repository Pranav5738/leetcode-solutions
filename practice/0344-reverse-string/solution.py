# Reverse String - Easy
# Practice solution (not a verified LeetCode submission)
# Time: O(n), Space: O(1)

class Solution:
    def reverseString(self, s: list[str]) -> None:
        for left in range(len(s) // 2):
            right = len(s) - 1 - left
            s[left], s[right] = s[right], s[left]
