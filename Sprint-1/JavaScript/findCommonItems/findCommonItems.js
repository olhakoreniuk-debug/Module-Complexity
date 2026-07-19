/**
 * Finds common items between two arrays.
 *
 * Original Time Complexity: O(n * m) because includes may scan the entire
 * second array for every item in the first array.
 * Original Space Complexity: O(n) for the filtered array and result Set.
 * Refactored Time Complexity: O(n + m) because each array is traversed once
 * and Set membership checks take O(1) on average.
 * Refactored Space Complexity: O(n + m) in the worst case.
 * Optimal Time Complexity: O(n + m), since both input arrays must be examined.
 *
 * @param {Array} firstArray - First array to compare
 * @param {Array} secondArray - Second array to compare
 * @returns {Array} Array containing unique common items
 */
export const findCommonItems = (firstArray, secondArray) => {
  const secondItems = new Set(secondArray);
  const commonItems = new Set();

  for (const item of firstArray) {
    if (secondItems.has(item)) {
      commonItems.add(item);
    }
  }

  return [...commonItems];
};
