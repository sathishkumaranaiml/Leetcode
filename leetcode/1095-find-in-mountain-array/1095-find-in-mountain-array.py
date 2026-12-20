# """
# This is MountainArray's API interface.
# You should not implement it, or speculate about its implementation
# """
#class MountainArray:
#    def get(self, index: int) -> int:
#    def length(self) -> int:

class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        peak=-1
        l=0
        n=mountainArr.length()
        h=n-1
        while(l<h):
            mid=(l+h)//2
            if mountainArr.get(mid)<mountainArr.get(mid+1):
                l=mid+1
            else:
                h=mid
        peak=h
        l=0
        h=peak-1
        while(l<=h):
            mid=(l+h)//2
            if mountainArr.get(mid)==target:
                return mid
            elif mountainArr.get(mid)<target:
                l=mid+1
            else:
                h=mid-1
        l=peak
        h=n-1
        while(l<=h):
            mid=(l+h)//2
            if mountainArr.get(mid)==target:
                return mid
            elif mountainArr.get(mid)<target:
                h=mid-1
            else:
                l=mid+1
        return -1



