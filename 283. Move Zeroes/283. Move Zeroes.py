#
# Problem: 283. Move Zeroes
# Difficulty: Easy
# Link: https://leetcode.com/problems/move-zeroes/submissions/2211619675/
# Language: python3
# Date: 2026-12-12


class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        if len(nums)>1:
            l,r=0,1
            while r<len(nums):
                if nums[l]!=0:
                    l+=1
                if nums[r]!=0:
                    nums[l],nums[r]=nums[r],nums[l]
                r+=1
