class Solution:
    def replaceDigits(self, s: str) -> str:
        res=""
        for i in range(1,len(s)):
            if s[i].isdigit():
                res+=chr(ord(s[i-1])+int(s[i])%26) 
            else:
                res+=s[i]
        return s[0]+res