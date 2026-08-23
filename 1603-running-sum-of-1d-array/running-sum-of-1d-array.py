class Solution:
    def runningSum(self, nums):
        total = 0
        answer = []

        for number in nums:
            total = total + number
            answer.append(total)

        return answer