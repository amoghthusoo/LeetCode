class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.mapping = dict(zip(products, prices))
        self.cnt = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:

        total = 0
        for i, prod in enumerate(product):
            total += self.mapping[prod] * amount[i]

        self.cnt += 1
        if(self.cnt % self.n == 0):
            return total * ((100 - self.discount) / 100)
        else:
            return total

# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)