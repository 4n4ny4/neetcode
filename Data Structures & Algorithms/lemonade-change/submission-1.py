class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        fives, tens = 0, 0
        for bill in bills:
            if bill == 5:
                fives += 1
            if bill == 10:
                tens += 1
            change = bill - 5
            if change == 5:
                if fives < 1:
                    return False
                fives -= 1
            if change == 15:
                if fives >= 1 and tens >= 1:
                    fives -= 1
                    tens -= 1
                elif fives >= 3:
                    fives -= 3
                else:
                    return False
        return True
                