class Solution:
    def arrangeCoins(self, n: int) -> int:
        i=1
        res=0
        temp=n
        while(i<=temp):
            res+=1
            temp-=i
            i+=1
        return res
