class Solution:
    def countElements(self, nums: list[int]) -> int:
        nums.sort()
        f=nums[0]
        j=0
        while( j<len(nums) and nums[j]==f):
            j+=1
        i=len(nums)-2
        l=nums[-1]
        while( i>=0 and nums[i]==l):
            i-=1
        if len(nums)==1:
            return 0
        res=len(nums)-(j+(len(nums)-i-1))
        if res<0:
            return 0
        else:
            return res