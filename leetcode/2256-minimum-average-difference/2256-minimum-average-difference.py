class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        pre=nums[0]
        total=sum(nums)
        suff=(total-pre)
        res=0
        n1,n2=1,len(nums)-1
        if n2==0:
            return 0
        m={}
        for i in range(1,len(nums)):
            res=(abs(pre//n1-suff//n2))
            m[i-1]=res
            pre+=nums[i]
            suff-=nums[i]
            n1+=1
            n2-=1
        res=math.ceil(total//len(nums))
        m[len(nums)-1]=res
        idx=min(m.values())
        for i,j in m.items():
            if idx==j:
                return i
