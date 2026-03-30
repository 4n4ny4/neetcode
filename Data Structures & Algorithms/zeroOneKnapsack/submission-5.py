class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        """
        strat:
        - given list of items each with a weight and profit and backpack of 
        certain cap
        - want to calculate max porfit wihtout exceeding backpack's cap

        dp knapsack problem:
        1. 2D array with capacities as col capacity x index in list of items range(len(profit))
        2. initialize first row and first col (first col fileld iwth 0 since cap of 0 is 0; first row is filled according to wether first item's weight fills cap (if so add that item's profit))
        3. Execute dp logic where we either skip the item or include the item of interest (access item above or profit of item + cached item above where capacity = profit of item + profit of all items before with cap = cap of bag - weight of new item you're adding)
        """

        # initialize array
        rows, cols = len(profit), capacity + 1
        dp = [[0] * cols for _ in range(rows)]

        # initalize first row and col
        # initalize first row
        for c in range(cols):
            if weight[0] <= c:
                dp[0][c] = profit[0]
        
        # execute dp logic with skip and include
        for r in range(1, rows):
            for c in range(1,cols):
                skip = dp[r - 1][c]
                include = 0
                if c - weight[r] >= 0:
                    newCap = c - weight[r]
                    include = profit[r] + dp[r -1][newCap]
                dp[r][c] = max(skip, include)

        for r in range(rows):
            for c in range(cols):
                print (dp[r][c])
            print('\n')
        return dp[rows - 1][cols - 1]
