#
# Problem: 3Sum
# Difficulty: Medium
# Link: https://leetcode.com/problems/3sum/submissions/2209563903/
# Language: python3
# Date: 2026-12-06


class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        r={};i=0
        while i<(len(nums)-2):
            p1=i+1;p2=len(nums)-1
            while p1<p2:
                sum1=nums[i]+nums[p1]+nums[p2]
                if sum1==0:
                    r[(nums[i],nums[p1],nums[p2])]=[nums[i],nums[p1],nums[p2]]
                    p1+=1
                elif sum1>0:
                    p2-=1
                else:
                    p1+=1
            while i>0 and i<len(nums)-1 and nums[i]==nums[i+1]:
                  i+=1
            i+=1
        return list(r.values())

        
