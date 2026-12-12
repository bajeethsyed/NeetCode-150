#
# Problem: 283. Move Zeroes
# Difficulty: Easy
# Link: https://leetcode.com/problems/move-zeroes/submissions/2215249827/
# Language: python3
# Date: 2026-12-12


class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        for i in range(len(nums)-1):
                l=i;r=i+1
                while r<len(nums):
                    nums[l],nums[r]=nums[r],nums[l]
                    l+=1
                    r+=1
