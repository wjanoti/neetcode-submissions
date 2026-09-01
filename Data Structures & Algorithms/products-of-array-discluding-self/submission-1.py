class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        pre = []
        for i in range(n):
            pre.append(nums[i] if i == 0 else nums[i] * pre[i-1])

        post = [0] * n
        for i in range(n - 1, -1, -1):
            post[i] = nums[i] if i == n - 1 else nums[i] * post[i+1]

        products = []
        for i in range(n):
            pre_value = pre[i-1] if i - 1 >= 0 else 1
            post_value = post[i+1] if i + 1 < n else 1
            products.append(pre_value * post_value)
        return products