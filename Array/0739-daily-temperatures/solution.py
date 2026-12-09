class Solution:
    def dailyTemperatures(self, temps):
        results = [0] * len(temps)
        stk = []

        for i, temp in enumerate(temps):
            while stk and temps[stk[-1]] < temp:
                index = stk.pop()
                results[index] = i - index
            stk.append(i)

        return results
