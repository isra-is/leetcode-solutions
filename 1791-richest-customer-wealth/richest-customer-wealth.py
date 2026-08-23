class Solution:
    def maximumWealth(self, accounts):
        richest = 0

        for customer in accounts:
            total = 0

            for money in customer:
                total = total + money

            if total > richest:
                richest = total

        return richest