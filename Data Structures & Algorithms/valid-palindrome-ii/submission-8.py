class Solution:
    def validPalindrome(self, s: str) -> bool:
        # Correct Answer
        # 2 Pointer Approach works easier than Stack Approach
        # O(n) extra space approach
        left, right = 0, len(s) - 1
        while left < right:
            if s[left] != s[right]:
                skipL, skipR = s[left + 1:right + 1], s[left:right]
                # Comparing left string to left reversal and right string to right reversal
                return (skipL == skipL[::-1] or skipR == skipR[::-1])
            left, right = left + 1, right - 1
        return True
        
        # My Answer
        #stack = []
        #i = 0
        #j = s[-1]
        #while i < len(s):
            #while j == len(s) - 1:
                #if (stack and
                    #s[i] == s[j]):
                    #i += 1
                    #j -= 1
                    #stack.append(s[i])
                    #print(stack)
                    #return True
                #else:
                    #stack.pop(s[i])
            #return False