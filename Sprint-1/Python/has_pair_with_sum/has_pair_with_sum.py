from typing import List, TypeVar

Number = TypeVar("Number", int, float)


def has_pair_with_sum(numbers: List[Number], target_sum: Number) -> bool:
    """
    Find if there is a pair of numbers that sum to a target value.

    Original time complexity: O(n^2) because the nested loops compare every
    possible pair in the worst case.
    Original space complexity: O(1).
    Refactored time complexity: O(n) because each number is visited once and
    set membership checks take O(1) on average.
    Refactored space complexity: O(n) for the set of previously seen numbers.
    O(n) time is optimal because each number may need to be inspected.
    """
    seen_numbers = set()

    for number in numbers:
        required_number = target_sum - number
        if required_number in seen_numbers:
            return True
        seen_numbers.add(number)

    return False
