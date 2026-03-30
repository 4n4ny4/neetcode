class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []
        prefix = []
        postfix = []
        total = 1
        for i in range(len(nums)):
            total *= nums[i]
            prefix.append(total)
        total = 1
        for item in nums[::-1]:
            total *= item
            postfix.append(total)
        postfix.reverse()
        print("postfix", postfix)
        print("prefix", prefix)
        for i in range(len(nums)):
            prefixNum = prefix[i-1] if i - 1 >= 0 else 1
            postfixNum = postfix[i+1] if i + 1 < len(nums) else 1
            output.append(prefixNum * postfixNum)
        return output