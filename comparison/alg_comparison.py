import timeit
from tabulate import tabulate

coins = [50, 25, 10, 5, 2, 1]


def find_coins_greedy(change_sum: int) -> dict:
    """
    Greedy algorithm for coin change. Always takes the largest possible coin first.
    Return dictionary with coins equivalent and its quantity for the given change amount."""
    coins_quantity = {}
    for coin in coins:
        quantity = change_sum // coin
        if quantity > 0:
            coins_quantity[coin] = quantity
        change_sum -= coin * quantity
        if change_sum == 0:
            break
    return coins_quantity


def find_min_coins(change_sum: int) -> dict:
    """
    Dynamic programming algorithm for coin change.
    Finds optimal (minimal number of coins) solution.
    Return dictionary with coins equivalent and its quantity for the given change amount.
    """
    # use change_sum as index
    min_coins_req = [0] + [float("inf")] * change_sum
    last_coin_used = [0] * (change_sum + 1)

    for sub_sum in range(1, change_sum + 1):
        for coin in coins:
            if sub_sum >= coin and min_coins_req[sub_sum - coin] + 1 < min_coins_req[sub_sum]:
                min_coins_req[sub_sum] = min_coins_req[sub_sum - coin] + 1
                last_coin_used[sub_sum] = coin

    coins_quantity = {}
    current_sum = change_sum

    # get coins and their amount
    while current_sum > 0:
        coin = last_coin_used[current_sum]
        coins_quantity[coin] = coins_quantity.get(coin, 0) + 1
        current_sum -= coin

    return coins_quantity


# universal timer
def time_algorithm(func, change_sum: int, num: int = 10):
    """Measure how long it takes for an algorithm to run."""
    return timeit.timeit(lambda: func(change_sum), number=num)


if __name__ == "__main__":
    user_input = input("Enter change amount: ")
    while True:
        try:
            change = int(user_input.strip())
            if change > 0:
                break
            else:
                user_input = input("Please enter a positive integer: ")
        except ValueError:
            user_input = input("Please enter a valid integer: ")

        if user_input.strip().isdigit() and int(user_input) > 0:
            change = int(user_input)
            break
        user_input = input("Please enter a positive integer: ")

    # run algorithms and measure time
    greedy_time = time_algorithm(find_coins_greedy, change)
    dynamic_time = time_algorithm(find_min_coins, change)

    greedy_res = find_coins_greedy(change)
    dynamic_res = find_min_coins(change)

    # prepare results for tabulate
    results = [
        ["Greedy", f"{greedy_time:.6f}", greedy_res],
        ["Dynamic", f"{dynamic_time:.6f}", dynamic_res],
    ]

    # print results table
    print(f"\n{'Results comparison for GREEDY and DYNAMIC algorithms':^20}")
    print(tabulate(results, headers=[
          "Algorithm", "Time", "Result"], tablefmt="grid"))
