from knapsack import KnapsackItem, KnapsackResult, Knapsack
import random


class Item(KnapsackItem):
    def __init__(self, value: int, weight: int):
        self.__value = value
        self.__weight = weight

    def weight(self):
        return self.__weight

    def value(self):
        return self.__value

    def __eq__(self, other):
        if not isinstance(other, Item):
            return False
        return self.value() == other.value() and self.weight() == other.weight()


def static_values():
    values = [300, 200, 400, 500]
    weights = [2, 1, 5, 3]
    limits = [1, 1, 1, 1]
    capacity = 10
    return values, weights, limits, capacity


def static_answer():
    return KnapsackResult(1200, (3, 2, 0))


def random_values(count: int = 5, limits=True) -> tuple[tuple[Item], tuple[int], int]:
    all_values = range(100, 100000, 15)
    all_weights = range(1, 1000)
    all_limits = range(1, 500)

    values = random.sample(all_values, count)
    weights = random.sample(all_weights, count)
    limits = random.sample(all_limits, count) if limits else [1 for _ in range(count)]
    capacity = random.randint(10, 10000)

    return values, weights, limits, capacity


def prepare(values, weights, limits, capacity):
    return [Item(values[i], weights[i]) for i in range(len(values))], limits, capacity


def test_naive():
    items, _, capacity = prepare(*static_values())
    ks = Knapsack(items, capacity)
    assert ks.naive() == static_answer()


def test_naive_with_limit():
    items, limits, capacity = prepare(*static_values())
    ks = Knapsack(items, capacity)
    assert ks.naive_with_limit(limits) == static_answer()


def test_iterative_with_limits():
    items, limits, capacity = prepare(*static_values())
    ks = Knapsack(items, capacity)
    assert ks.iterative_with_limit(limits) == static_answer()


def test_random_comp_naive_with_naive_with_limit():
    for _ in range(500):
        items, limits, capacity = prepare(*random_values(limits=False))
        ks = Knapsack(items, capacity)
        assert ks.naive() == ks.naive_with_limit(limits)


def test_random_comp_iterative_with_limit_with_naive_with_limit():
    for _ in range(50):
        items, limits, capacity = prepare(*random_values())
        ks = Knapsack(items, capacity)
        assert ks.iterative_with_limit(limits) == ks.naive_with_limit(limits)


def test_random_iterative_with_limits():
    for _ in range(50):
        items, limits, capacity = prepare(*random_values(count=20))
        ks = Knapsack(items, capacity)
        ks.iterative_with_limit(limits)
    assert 1 == 1
