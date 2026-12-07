class FreqStack:

    def __init__(self):
        self.history = []
        self.freq = {}

    def push(self, val: int) -> None:
        self.history.append(val)
        self.freq[val] = self.freq.get(val, 0) + 1
        

    def pop(self) -> int:
        max_freq = max(self.freq.values())

        for i in range(len(self.history)-1, -1, -1):
            val = self.history[i]
            if self.freq[val] == max_freq:
                self.history.pop(i)
                self.freq[val] -=1

                if self.freq[val] ==0:
                    del self.freq[val]
                
                return val


        


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()