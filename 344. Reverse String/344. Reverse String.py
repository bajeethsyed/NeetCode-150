#
# Problem: 344. Reverse String
# Difficulty: Easy
# Link: https://leetcode.com/problems/reverse-string/submissions/2215264431/
# Language: python3
# Date: 2026-12-12


class Solution:
    def reverseString(self, s: list[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        st=0;ed=len(s)-1
        while st<ed:
            s[st],s[ed]=s[ed],s[st]
            st+=1;ed-=1
