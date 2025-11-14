class Solution:
    def money(self,i,n,dp,a):
        if i>n:
            return 0
        if i in dp:
            return dp[i]
        take = a[i]+self.money(i+2,n,dp,a)
        not_take = self.money(i+1,n,dp,a)
        dp[i] = max(take,not_take)
        return dp[i]
    def rob(self, nums: List[int]) -> int:
        dp={}
        n=len(nums)
        if n == 1:
            return nums[0]
        first = self.money(0,n-2,dp,nums)
        dp.clear()
        last = self.money(1,n-1,dp,nums)
        return max(first,last)