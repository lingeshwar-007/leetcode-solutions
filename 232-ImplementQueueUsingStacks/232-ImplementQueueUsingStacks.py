# Last updated: 12/16/2026, 11:39:51 AM
class MyQueue:

    def __init__(self):
        self.stack=[]
        self.stack2=[]

    def push(self, x: int) -> None:
        self.stack.append(x)

    def pop(self) -> int:
        for i in range(len(self.stack)):
            self.stack2.append(self.stack.pop())
        d=self.stack2.pop()
        self.stack=[]
        for i in range(len(self.stack2)):
            self.stack.append(self.stack2.pop())
        return d

    def peek(self) -> int:
        return self.stack[0]

    def empty(self) -> bool:
        if self.stack:
            return False
        else:
            return True
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()