#Leetcode:155 Min Stack
class MinStack:

    def __init__(self):
        self.stack=[]

        
    def push(self, value: int) -> None:
        if len(self.stack)!=0:
            if self.stack[-1][1]>value:
                self.stack.append((value,value))
            else:
                self.stack.append((value,self.stack[-1][1]))
        else:
            self.stack.append((value,value))


    def pop(self) -> None:
        if len(self.stack)!=0:
            return self.stack.pop()
        return None

        
    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        return self.stack[-1][1]

#Leetcode:232
class MyQueue:

    def __init__(self):
        self.s1=[]
        self.s2=[]
        
    def push(self, x: int) -> None:
        return self.s1.append(x)
        

    def pop(self) -> int:
        if len(self.s2)==0:
            while len(self.s1)>0:
                self.s2.append(self.s1.pop())
        if len(self.s2)==0:
            return None
        return self.s2.pop()

        

    def peek(self) -> int:
        if len(self.s2)==0:
            while len(self.s1)>0:
                self.s2.append(self.s1.pop())
        if len(self.s2)==0:
            return None
        return self.s2[-1]
        
        

    def empty(self) -> bool:
        if len(self.s1)==0 and len(self.s2)==0:
            return True
        return False
