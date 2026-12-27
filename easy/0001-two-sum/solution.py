class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # Check earlier indices before storing this one to avoid reusing it.
        seen = {}
        for index, value in enumerate(nums):
            complement = target - value
            if complement in seen:
                return [seen[complement], index]
            seen[value] = index

        return []
