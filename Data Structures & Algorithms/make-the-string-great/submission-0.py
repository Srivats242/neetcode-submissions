class Solution:
    def makeGood(self, s: str) -> str:
        for i in s:
            for j in s:
                if len(s) == 1:
                    return s
                elif i != j:
                    return ""
                else:
                    return ""
        pass
