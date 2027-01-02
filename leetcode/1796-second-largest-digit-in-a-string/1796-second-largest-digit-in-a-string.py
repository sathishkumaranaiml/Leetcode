class Solution:
    def secondHighest(self, s: str) -> int:
        f=0
        for i in s:
            if i.isdigit():
                res=int(i)
                f=1
                break
        if f==0:
            return -1
        s1=-1
        for i in s:
            if i.isdigit():
                d=int(i)
                if res<d:
                    s1=res
                    res=d
                elif s1<d and res!=d:
                    s1=d
        return s1 if s1!=res else -1
            