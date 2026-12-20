class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        f=-1
        l,h=0,len(nums)-1
        while(l<=h):
            mid=(l+h)//2
            if nums[mid]==target:
                f=mid
                h=mid-1
            elif nums[mid]<target:
                l=mid+1
            else:
                h=mid-1
        lt=-1
        l,h=0,len(nums)-1
        while(l<=h):
            mid=(l+h)//2
            if nums[mid]==target:
                lt=mid
                l=mid+1
            elif nums[mid]<target:
                l=mid+1
            else:
                h=mid-1
        return [f,lt]
