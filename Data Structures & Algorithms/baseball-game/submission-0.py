class Solution:
    def calPoints(self, operations: List[str]) -> int:
        total = 0
        record = []

        for i in operations :
            n = len(record)
            if i == '+':
                sum = record[n-1] + record[n-2]
                record.append(sum)

            elif i == 'D':
                twice = record[n-1]*2
                record.append(twice)

            elif i == 'C':
                record.pop()

            else:
                record.append(int(i))
        
        for s in record:
            total += s
        
        return total

        