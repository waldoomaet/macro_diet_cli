from abc import ABC, abstractmethod
from collections import Counter

class KnapsackItem(ABC):
    @abstractmethod
    def weight(self) -> int:
        pass

    @abstractmethod
    def value(self) -> int:
        pass


class KnapsackResult:
    def __init__(self, value: int, items: tuple[int]):
        self.value = value
        self.items = Counter(items)

    def __eq__(self, other):
        if not isinstance(other, KnapsackResult):
            return False
        return self.value == other.value and sorted(self.items) == sorted(other.items)

    def __str__(self):
        return f"{self.value}, {self.items}"


class Knapsack:
    def __init__(self, items: list[KnapsackItem], capacity: int):
        self.items = items
        self.capacity = capacity

    def iterative_with_limit(self, limits: list[int]) -> KnapsackResult:
        val_len = len(self.items)
        dp = []
        lc = []
        for i in range(val_len):
            if i == 0:
                item = self.items[i]
                v = item.value()
                w = item.weight()
                dp_row = []
                lc_row = []
                for cap in range(self.capacity + 1):
                    k = min(limits[i], cap // w)
                    dp_row.append(v * k)
                    lc_row.append(k)
                dp.append(dp_row)
                lc.append(lc_row)
            else:
                dp.append([0] * (self.capacity + 1))
                lc.append([0] * (self.capacity + 1))

        for i in range(1, val_len):
            item = self.items[i]
            v = item.value()
            w = item.weight()
            for cap in range(1, self.capacity + 1):
                # no item as default
                best = dp[i - 1][cap]
                best_limit = 0
                for limit in range(limits[i]):
                    limit += 1
                    if w * limit <= cap:
                        curr = dp[i - 1][cap - w * limit] + v * limit
                        if curr > best:
                            best = curr
                            best_limit = limit
                dp[i][cap] = best
                lc[i][cap] = best_limit

        counts = []
        cap = self.capacity

        for i in range(val_len - 1, -1, -1):
            k = lc[i][cap]
            counts.extend([i] * k)
            cap -= self.items[i].weight() * k

        return KnapsackResult(dp[val_len - 1][self.capacity], tuple(counts))

    def naive_with_limit(self, limits: list[int]) -> KnapsackResult:
        memo = [
            [None for _ in range(self.capacity + 1)] for _ in range(len(self.items))
        ]

        def rec(n, capacity):
            if capacity <= 0 or n < 0:
                return (0, ())
            if memo[n][capacity] is not None:
                return memo[n][capacity]

            item: KnapsackItem = self.items[n]
            v = item.value()
            w = item.weight()

            best = rec(n - 1, capacity)
            for i in range(1, limits[n] + 1):
                if w * i <= capacity:
                    val, comb = rec(n - 1, capacity - w * i)
                    candidate = (val + v * i, comb + (n,) * i)
                    if candidate[0] > best[0]:
                        best = candidate

            memo[n][capacity] = best
            return best

        result = rec(len(self.items) - 1, self.capacity)
        return KnapsackResult(*result)

    def naive(self) -> KnapsackResult:
        def rec(n, capacity):
            if capacity <= 0 or n < 0:
                return 0, ()

            item: KnapsackItem = self.items[n]
            v = item.value()
            w = item.weight()

            best = rec(n - 1, capacity)
            if w <= capacity:
                val, comb = rec(n - 1, capacity - w)
                candidate = (val + v, comb + (n,))
                if candidate[0] > best[0]:
                    best = candidate
            return best

        result = rec(len(self.items) - 1, self.capacity)
        return KnapsackResult(*result)
