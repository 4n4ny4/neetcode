class Solution:
    def calPoints(self, operations: List[str]) -> int:
        totalScore = 0
        record = []
        for i in range(len(operations)):
            op = operations[i]
            if op == '+':
                totalScore += (record[-1] + record[-2])
                record.append(record[-1] + record[-2])
            elif op == 'D':
                record.append(record[-1] * 2)
                totalScore += record[-1]
            elif op == 'C':
                totalScore -= record[-1]
                record.pop()
            else:
                op = int(op)
                record.append(op)
                totalScore += op
        return totalScore

        