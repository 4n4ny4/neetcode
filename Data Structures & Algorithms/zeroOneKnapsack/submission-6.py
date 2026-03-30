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

        Learnings
        __________
        1. don't include the first row and col when you're filling out rest of array; these are meant to be base cases
        2. set include = 0 bc you want to take max(skip, include) and if you can't include then you want to set include to 0 so max is calcualted properly

        """

        # initialize array
        rows, cols = len(profit), capacity + 1
        prevRow = [0] * (capacity + 1)
        for c in range(1, cols):
           if weight[0] <= c:
                prevRow[c] = profit[0] 
        curRow = [0] * (capacity + 1)
        # execute dp logic with skip and include
        for i in range(1, rows):
            for c in range(1,cols):
                skip = prevRow[c]
                include = 0
                if c - weight[i] >= 0:
                    newCap = c - weight[i]
                    include = profit[i] + prevRow[newCap]
                curRow[c] = max(skip, include)
            prevRow = curRow
            curRow = [0] * (capacity + 1)
        return prevRow[cols - 1]

        
   
