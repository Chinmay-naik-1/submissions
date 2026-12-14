class Solution:
    def calPoints(self, operations: List[str]) -> int:
        record = []

        for i in operations :
            if i == '+':
                plus = record[-1] + record[-2]
                record.append(plus)

            elif i == 'D':
                twice = record[-1]*2
                record.append(twice)

            elif i == 'C':
                record.pop()

            else:
                record.append(int(i))
        
        return sum(record)

        