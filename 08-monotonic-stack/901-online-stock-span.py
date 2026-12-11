
class StockSpanner(object):

    def __init__(self):
        self.stack = []
        self.day = 0

    def next(self, price):
        while self.stack and self.stack[-1][0] <= price:
            self.stack.pop()

        if self.stack:
            span = self.day - self.stack[-1][1]
        else:
            span = self.day + 1

        self.stack.append((price, self.day))
        self.day += 1

        return span

stock=StockSpanner()
prices = [100, 80, 60, 70, 60, 75, 85]
for price in prices:
    print(stock.next(price))