# food = [Food(), ...]
# limit = Food()

# wrapper = wrap(food, values: list[int], limit: Food)
# diet = wrapper.knapsack() # returns an unwrapped version aka a list[Food]

from src.food import Food

# TODO: base class that requires basic operations required for this. Use base class instead of hardcoded Food


class KnapsackWrapper:
    # TODO: limit for bounded variant
    def __init__(self, items: list[Food], values: list[int], capacity: Food):
        self.items = items
        self.values = values
        self.capacity = capacity

    def weight(self, indexes: list[int]) -> Food:
        total_weight = Food("sum")
        for i in indexes:
            total_weight += self.items[i]
        return total_weight

    # this should be a heuristic that combines maximum weight and maximum value
    def value(self, indexes: list[int]) -> int:
        return sum([self.values[i] for i in indexes])

    def knapsack_brute_force(self):
        # item_comb should just be a list of indexes
        def rec(item_comb: list[int], depth: int):
            if len(self.items) == depth or self.weight(item_comb) > self.capacity:
                return (
                    item_comb
                    if self.weight(item_comb) <= self.capacity
                    else [])
            n = len(item_comb)
            without_item = rec(item_comb, depth + 1)
            with_item = rec(item_comb + [n], depth + 1)
            return (
                with_item
                if self.value(with_item) > self.value(without_item)
                else without_item)
        return [self.items[i] for i in rec([], 0)]
