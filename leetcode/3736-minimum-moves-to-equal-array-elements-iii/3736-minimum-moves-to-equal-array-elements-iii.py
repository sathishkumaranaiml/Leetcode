class Solution:
    def minMoves(self, nums: List[int]) -> int:
        if len(nums)==0:
            return 0
            
        maxi=max(nums)
        res=0
        for i in nums:
            res+=maxi-i
        return res