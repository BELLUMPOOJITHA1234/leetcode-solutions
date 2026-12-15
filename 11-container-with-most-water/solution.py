// 55 ms | 29.2 MB
class Solution:
    def maxArea(self, height: list[int]) -> int:
        left=0
        right=len(height)-1
        ans=0
        while left<right:
            wid=right-left
            hei=min(height[left],height[right])
            area=wid*hei
            ans=max(ans,area)
            if height[left]<height[right]:
                left+=1
            else:
                right-=1
        return ans