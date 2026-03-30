# import math
# # class Solution:
# #     def minEatingSpeed(self, piles: List[int], h: int) -> int:
# #         """
# #         strat:
# #         - given:
# #             - piles = array of piles of bananas
# #             - h - number of hours to eat all bananas
# #             - k - banananas per hour eating rate
# #             - each hour choose a pile of bananas and eat k bananas
# #             - if the pile has less than k bananas, you may finish pile but can't
# #             eat from another pile in same hour
# #         goal:
# #             - return min eating rate (k) so you can eat all bananas within h hours

# #         strat:
# #             - if the length of array = h, make k = max(array)
# #             - if length of array < h, k < max(array)
# #             - if length of array > h, not possible to create sol

# #             so we know k must range between 1 and max(array)
# #                 - imagine we have an array of numbers 1 to max(array)
# #                 - perform binary search to see if the resulting number of hours we get is < or > h

# #         1 2 3 4 5 


# #         """

# #         maxi = max(piles)
# #         mini = 1
        

# #         def binarySearch(maximum, minimum):
# #             # calculate k
# #             k = (maximum + minimum) // 2
# #             print("k", k)
# #             # calculate number of hours it'd take with this k
# #             hours = 0
# #             for n in piles:
# #                 if n > k or n < k:
# #                     hours += (n // k) + 1
# #                 else:
# #                     hours += (n // k)
# #             print("hours", hours)
# #             if hours == h:
# #                 print("i'm returning something", k)
# #                 return k
# #             elif hours > h:
# #                 print("my hours is greater than h")
# #                 return binarySearch(k + 1, maximum)
# #             if hours < h:
# #                 # check if a smaller k is possible
# #                 newK = k - 1 
# #                 hrs = 0
# #                 for n in piles:
# #                     if n > newK or n < newK:
# #                         hrs += (n // newK) + 1
# #                     else:
# #                         hrs += (n // newK)
# #                 if hrs > h:
# #                     return k
# #                 else:
# #                     return binarySearch(minimum, k - 1)
# #         return binarySearch(maxi, mini)
          
              
# class Solution:
#     def minEatingSpeed(self, piles: List[int], h: int) -> int:
#         maxi = max(piles)
#         mini = 1

#         def binarySearch(maximum, minimum):
#             if minimum == maximum:  # Base case to stop recursion
#                 return minimum

#             # Calculate k
#             k = (maximum + minimum) // 2
#             print("k", k)

#             # Calculate number of hours it'd take with this k
#             hours = 0
#             for n in piles:
#                 hours += math.ceil(n / k)
#             print("hours", hours)

#             if hours > h:
#                 print("my hours is greater than h")
#                 return binarySearch(maximum, k + 1)  # Search higher k
#             else:
#                 # Check if a smaller k is possible
#                 return binarySearch(k, minimum)  # Search lower k

#         return binarySearch(maxi, mini)

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        maxi = max(piles)
        mini = 1

        def binarySearch(maximum, minimum):
            if minimum == maximum:  # Base case to stop recursion
                return minimum

            # Calculate k
            k = (maximum + minimum) // 2
            print("k", k)

            # Calculate number of hours it'd take with this k
            hours = 0
            for n in piles:
                hours += (n + k - 1) // k  # Ceiling of n / k
            print("hours", hours)

            if hours > h:
                print("my hours is greater than h")
                return binarySearch(maximum, k + 1)  # Search higher k
            else:
                # If hours <= h, search for a smaller k
                return binarySearch(k, minimum)  # Search lower k

        return binarySearch(maxi, mini)

