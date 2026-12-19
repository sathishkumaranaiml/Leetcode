class Solution:
    def nextGreatestLetter(self, letter: list[str], target: str) -> str:
        ans=letter[0]
        l=0
        h=len(letter)-1
        char=ord(target)
        while(l<=h):
            mid=(l+h)//2
            if ord(letter[mid])>char:
                ans=letter[mid]
                h=mid-1
            else:
                l=mid+1
        return ans
            
