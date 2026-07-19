/**
 * Remove duplicate values from a sequence, preserving the order of the first occurrence of each value.
 *
 * Original Time Complexity: O(n^2) in the worst case because every new item
 * may be compared with all previously collected unique items.
 * Original Space Complexity: O(n) for the array of unique items.
 * Refactored Time Complexity: O(n) on average because constructing a Set
 * visits each item once and Set insertion takes O(1) on average.
 * Refactored Space Complexity: O(n) for the Set and returned array.
 * Optimal Time Complexity: O(n), since every input item must be examined.
 *
 * @param {Array} inputSequence - Sequence to remove duplicates from
 * @returns {Array} New sequence with duplicates removed
 */
export function removeDuplicates(inputSequence) {
  return [...new Set(inputSequence)];
}
