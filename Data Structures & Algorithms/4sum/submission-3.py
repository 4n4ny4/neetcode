class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        # res = []  # No longer needed as a global accumulator

        def kSum(k, start, target):
            # Base case: 2-Sum
            if k == 2:
                two_sum_results = [] # Store results for this specific 2-sum call
                l, r = start, len(nums) - 1
                while l < r:
                    current_sum = nums[l] + nums[r]
                    if current_sum < target:
                        l += 1
                    elif current_sum > target:
                        r -= 1
                    else:
                        two_sum_results.append([nums[l], nums[r]])
                        l += 1
                        r -= 1
                        while l < r and nums[l] == nums[l-1]:
                            l += 1
                        while l < r and nums[r] == nums[r+1]:
                            r -= 1
                return two_sum_results # Return the 2-sum results
            else:
                # Recursive step
                current_k_sum_results = [] # Store results for this specific k-sum call
                # Corrected loop range: ensures there are enough elements for k-1 sum
                for j in range(start, len(nums) - k + 1):
                    if j > start and nums[j] == nums[j-1]:
                        continue
                    
                    # Call kSum recursively and get its results
                    sub_results = kSum(k - 1, j + 1, target - nums[j])
                    
                    # Combine the current element with the sub-results
                    for sub_list in sub_results:
                        current_k_sum_results.append([nums[j]] + sub_list)
                
                return current_k_sum_results # Return the k-sum results

        return kSum(4, 0, target) # Initial call to kSum, which will return the final 4-sum results