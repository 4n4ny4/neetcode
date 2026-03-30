class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        sums = [0] * k
        nums.sort(reverse=True)
        if sum(nums) % k:
            return False
        target = sum(nums) // k
        if nums[0] > target:
            return False

        def dfs(i):
            if i == len(nums):
                for j in range(k):
                    if sums[j] != target:
                        return False
                return True
            seen = set()
            for j in range(k):
                if sums[j] + nums[i] > target or sums[j] in seen:
                    continue
                seen.add(sums[j])
                sums[j] += nums[i]
                if dfs(i + 1):
                    return True
                sums[j] -= nums[i]
            return False
        return dfs(0)
        