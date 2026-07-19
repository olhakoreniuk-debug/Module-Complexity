from typing import Dict, Tuple


COINS = (200, 100, 50, 20, 10, 5, 2, 1)


def ways_to_make_change(total: int) -> int:
    """
    Given access to coins with the values 1, 2, 5, 10, 20, 50, 100, 200, returns a count of all of the ways to make the passed total value.

    For instance, there are two ways to make a value of 3: with 3x 1 coins, or with 1x 1 coin and 1x 2 coin.
    """
    if total <= 0:
        return 0

    return ways_to_make_change_helper(total, COINS, {})


def ways_to_make_change_helper(
    total: int,
    coins: Tuple[int, ...],
    cache: Dict[Tuple[int, Tuple[int, ...]], int],
) -> int:
    """
    Helper function for ways_to_make_change to avoid exposing the coins parameter to callers.
    """
    if total == 0:
        return 1
    if total < 0 or len(coins) == 0:
        return 0

    if len(coins) == 1:
        return int(total % coins[0] == 0)

    cache_key = (total, coins)
    if cache_key not in cache:
        coin = coins[0]
        ways = 0

        for amount_from_coin in range(0, total + 1, coin):
            remaining_total = total - amount_from_coin
            ways += ways_to_make_change_helper(
                remaining_total, coins[1:], cache
            )

        cache[cache_key] = ways

    return cache[cache_key]
