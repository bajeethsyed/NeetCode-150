#
# Problem: 680. Valid Palindrome II
# Difficulty: Easy
# Link: https://leetcode.com/problems/valid-palindrome-ii/
# Language: python3
# Date: 2026-12-12


class Solution:
    def validPalindrome(self, s: str) -> bool:
        st=0;ed=len(s)-1
        while st<=ed:
            if s[st]==s[ed]:
                st+=1;ed-=1
            else:
                def fun1(arr):
                    st=0;ed=len(arr)-1
                    while st<=ed:
                        if arr[st]==arr[ed]:
                            st+=1;ed-=1
                        else:
                            return False
                    return True
                return fun1(s[st+1:ed+1]) or fun1(s[st:ed])
        return True
        
