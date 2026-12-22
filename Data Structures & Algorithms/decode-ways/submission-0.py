class Solution:
    def numDecodings(self, s: str) -> int:
        if(s[0] == '0'):
            return 0
        
        else:
            return len(s)

        