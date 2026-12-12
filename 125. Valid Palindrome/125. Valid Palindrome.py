#
# Problem: 125. Valid Palindrome
# Difficulty: Easy
# Link: https://leetcode.com/problems/valid-palindrome/submissions/2215264824/
# Language: python3
# Date: 2026-12-12


class Solution:
    def isPalindrome(self, s: str) -> bool:
        st=0;ed=len(s)-1
        while st<ed:
            if not s[st].isalnum():
                st+=1
            elif not s[ed].isalnum():
                ed-=1
            elif s[st].lower()!=s[ed].lower():
                return False
            else:
                st+=1;ed-=1
        return True
