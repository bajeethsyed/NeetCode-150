#
# Problem: 167. Two Sum II - Input Array Is Sorted
# Difficulty: Medium
# Link: https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/submissions/2208672491/
# Language: python3
# Date: 2026-12-03


class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        # Since array is sorted then we have to use Two-Pointer
        i=0;j=len(numbers)-1
        while i<j:
            if numbers[i]+numbers[j]==target:
                return [i+1,j+1]
            elif numbers[i]+numbers[j]>target:
                j-=1
            else:
                i+=1
        return -1
