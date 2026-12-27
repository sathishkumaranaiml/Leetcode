
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        m=Counter(bulbs)
        res=[]
        for i in m:
            if m[i]%2!=0:
                res.append(i)
        res.sort()
        return res