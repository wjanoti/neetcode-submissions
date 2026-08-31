class MinStack:

    stack = []
    min_value = 2**32

    def __init__(self):
        self.stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if val < self.min_value:
            self.min_value = val

    def pop(self) -> None:
        if self.stack:
            self.stack.pop()
            
    def top(self) -> int:
        if self.stack:
            return self.stack[len(self.stack) - 1]

    def getMin(self) -> int:
        min_val = 2**32
        if not self.stack:
            return -1
        for v in self.stack:
            if v < min_val:
                min_val = v
        return min_val

        
