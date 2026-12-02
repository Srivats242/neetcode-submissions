class Solution:
    def validPalindrome(self, s: str) -> bool:
        # My Answer
        stack = []
        i = 0
        j = s[-1]
        while i < len(s):
            while j == len(s) - 1:
                if (stack and
                    stack[i] == s[j]):
                    #i += 1
                    #j-=1
                    stack.append(s[j])
                    #print(stack)
                    return True
            return False