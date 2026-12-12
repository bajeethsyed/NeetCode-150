#
# Problem: 75. Sort Colors
# Difficulty: Medium
# Link: https://leetcode.com/problems/sort-colors/description/
# Language: python3
# Date: 2026-12-12


class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # Using Dutch National Flag
         
        low,mid=0,0
        high = len(nums)-1
        while mid<=high:
            if nums[mid]==0:
                nums[mid] = nums[low]
                nums[low] = 0
                mid+=1
                low+=1
            elif nums[mid]==1:
                mid+=1
            else:
                nums[mid], nums[high] = nums[high], nums[mid]
                high-=1
