class Solution:
    def isPalindrome(self, s: str) -> bool:
        right=len(s)-1
        left=0
        for i in range(len(s)):
            if not s[left].isalnum():
                left+=1
            elif not s[right].isalnum():
                right-=1
            elif s[left].lower()==s[right].lower():
                left+=1
                right-=1
            else:
                return False
        return True

        