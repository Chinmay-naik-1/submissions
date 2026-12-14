class Solution:
    def calPoints(self, operations: List[str]) -> int:
        total = 0
        record = []

        for i in operations :
            if i == '+':
                sum = record[-1] + record[-2]
                record.append(sum)

            elif i == 'D':
                twice = record[-1]*2
                record.append(twice)

            elif i == 'C':
                record.pop()

            else:
                record.append(int(i))
        
        for s in record:
            total += s
        
        return total

        