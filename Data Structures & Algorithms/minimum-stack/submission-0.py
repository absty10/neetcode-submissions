class MinStack:

    def __init__(self):
        self.stack = []
        self.mins = []      # mins[i] = smallest value in stack[0..i]

    def push(self, val):
        self.stack.append(val)
        if self.mins:
            self.mins.append(min(val, self.mins[-1]))
        else:
            self.mins.append(val)

    def pop(self):
        self.stack.pop()
        self.mins.pop()

    def top(self):
        return self.stack[-1]

    def getMin(self):
        return self.mins[-1]
        
