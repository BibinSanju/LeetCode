# LeetCode Practice Portfolio

A curated collection of my LeetCode solutions, organized by algorithm pattern for fast revision, interview preparation, and steady problem-solving growth. Every solution is written in Python and stored with its problem statement for easy review.

<p align="center">
  <a href="https://leetcode.com/u/bibinsanju/">
    <img alt="LeetCode Profile" src="https://img.shields.io/badge/LeetCode-bibinsanju-FFA116?style=for-the-badge&logo=leetcode&logoColor=black">
  </a>
  <img alt="Python" src="https://img.shields.io/badge/Python-100%25-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img alt="Solved" src="https://img.shields.io/badge/Solved-86-2EA44F?style=for-the-badge">
</p>

## Progress Snapshot

| Total Solved | Easy | Medium | Hard | Primary Language |
| ---: | ---: | ---: | ---: | :--- |
| 86 | 46 | 36 | 4 | Python |

## Strongest Areas

| Algorithm Pattern | Problems Solved |
| --- | ---: |
| Two Pointers | 17 |
| Hash Map and Frequency | 15 |
| Sliding Window | 13 |
| Greedy | 8 |
| Basic Array and String | 6 |
| Bit Manipulation | 6 |

## Featured Hard Problems

| Problem | Core Idea |
| --- | --- |
| [0004-median-of-two-sorted-arrays](https://github.com/BibinSanju/LeetCode/tree/master/Divide%20and%20Conquer/0004-median-of-two-sorted-arrays) | Binary partition and divide-and-conquer reasoning |
| [0042-trapping-rain-water](https://github.com/BibinSanju/LeetCode/tree/master/Two%20Pointers/0042-trapping-rain-water) | Two-pointer boundary optimization |
| [0135-candy](https://github.com/BibinSanju/LeetCode/tree/master/Greedy/0135-candy) | Greedy passes with local constraints |
| [0218-the-skyline-problem](https://github.com/BibinSanju/LeetCode/tree/master/Divide%20and%20Conquer/0218-the-skyline-problem) | Sweep line and ordered active heights |

## Repository Structure

```text
Algorithm Category/
  0000-problem-slug/
    0000-problem-slug.py
    README.md
```

- Each problem folder contains one accepted solution file and the matching problem statement.
- The top-level index is grouped by primary algorithm pattern to make revision easier.
- `stats.json` tracks solved counts, difficulty split, and file hashes.
- [GUIDE.md](GUIDE.md) documents the workflow for adding or updating solutions.

## Maintenance

Run these from the repository root after adding or improving a solution:

```powershell
python sync_stats.py --write
python sync_stats.py --check
```

The solution index below is generated from the folder structure by `sync_stats.py`.

<!---Algorithm Categories Start-->
# Algorithm Categories
## Hash Map and Frequency
| Problem |
| ------- |
| [0001-two-sum](https://github.com/BibinSanju/LeetCode/tree/master/Hash%20Map%20and%20Frequency/0001-two-sum) |
| [0036-valid-sudoku](https://github.com/BibinSanju/LeetCode/tree/master/Hash%20Map%20and%20Frequency/0036-valid-sudoku) |
| [0049-group-anagrams](https://github.com/BibinSanju/LeetCode/tree/master/Hash%20Map%20and%20Frequency/0049-group-anagrams) |
| [0128-longest-consecutive-sequence](https://github.com/BibinSanju/LeetCode/tree/master/Hash%20Map%20and%20Frequency/0128-longest-consecutive-sequence) |
| [0169-majority-element](https://github.com/BibinSanju/LeetCode/tree/master/Hash%20Map%20and%20Frequency/0169-majority-element) |
| [0205-isomorphic-strings](https://github.com/BibinSanju/LeetCode/tree/master/Hash%20Map%20and%20Frequency/0205-isomorphic-strings) |
| [0242-valid-anagram](https://github.com/BibinSanju/LeetCode/tree/master/Hash%20Map%20and%20Frequency/0242-valid-anagram) |
| [0290-word-pattern](https://github.com/BibinSanju/LeetCode/tree/master/Hash%20Map%20and%20Frequency/0290-word-pattern) |
| [0349-intersection-of-two-arrays](https://github.com/BibinSanju/LeetCode/tree/master/Hash%20Map%20and%20Frequency/0349-intersection-of-two-arrays) |
| [0350-intersection-of-two-arrays-ii](https://github.com/BibinSanju/LeetCode/tree/master/Hash%20Map%20and%20Frequency/0350-intersection-of-two-arrays-ii) |
| [0383-ransom-note](https://github.com/BibinSanju/LeetCode/tree/master/Hash%20Map%20and%20Frequency/0383-ransom-note) |
| [0454-4sum-ii](https://github.com/BibinSanju/LeetCode/tree/master/Hash%20Map%20and%20Frequency/0454-4sum-ii) |
| [0532-k-diff-pairs-in-an-array](https://github.com/BibinSanju/LeetCode/tree/master/Hash%20Map%20and%20Frequency/0532-k-diff-pairs-in-an-array) |
| [0923-3sum-with-multiplicity](https://github.com/BibinSanju/LeetCode/tree/master/Hash%20Map%20and%20Frequency/0923-3sum-with-multiplicity) |
| [2133-check-if-every-row-and-column-contains-all-numbers](https://github.com/BibinSanju/LeetCode/tree/master/Hash%20Map%20and%20Frequency/2133-check-if-every-row-and-column-contains-all-numbers) |
| [3545-minimum-deletions-for-at-most-k-distinct-characters](https://github.com/BibinSanju/LeetCode/tree/master/Hash%20Map%20and%20Frequency/3545-minimum-deletions-for-at-most-k-distinct-characters) |
| [3731-find-missing-elements](https://github.com/BibinSanju/LeetCode/tree/master/Hash%20Map%20and%20Frequency/3731-find-missing-elements) |
| [3842-toggle-light-bulbs](https://github.com/BibinSanju/LeetCode/tree/master/Hash%20Map%20and%20Frequency/3842-toggle-light-bulbs) |
## Two Pointers
| Problem |
| ------- |
| [0011-container-with-most-water](https://github.com/BibinSanju/LeetCode/tree/master/Two%20Pointers/0011-container-with-most-water) |
| [0027-remove-element](https://github.com/BibinSanju/LeetCode/tree/master/Two%20Pointers/0027-remove-element) |
| [0031-next-permutation](https://github.com/BibinSanju/LeetCode/tree/master/Two%20Pointers/0031-next-permutation) |
| [0042-trapping-rain-water](https://github.com/BibinSanju/LeetCode/tree/master/Two%20Pointers/0042-trapping-rain-water) |
| [0075-sort-colors](https://github.com/BibinSanju/LeetCode/tree/master/Two%20Pointers/0075-sort-colors) |
| [0088-merge-sorted-array](https://github.com/BibinSanju/LeetCode/tree/master/Two%20Pointers/0088-merge-sorted-array) |
| [0125-valid-palindrome](https://github.com/BibinSanju/LeetCode/tree/master/Two%20Pointers/0125-valid-palindrome) |
| [0151-reverse-words-in-a-string](https://github.com/BibinSanju/LeetCode/tree/master/Two%20Pointers/0151-reverse-words-in-a-string) |
| [0167-two-sum-ii-input-array-is-sorted](https://github.com/BibinSanju/LeetCode/tree/master/Two%20Pointers/0167-two-sum-ii-input-array-is-sorted) |
| [0189-rotate-array](https://github.com/BibinSanju/LeetCode/tree/master/Two%20Pointers/0189-rotate-array) |
| [0283-move-zeroes](https://github.com/BibinSanju/LeetCode/tree/master/Two%20Pointers/0283-move-zeroes) |
| [0392-is-subsequence](https://github.com/BibinSanju/LeetCode/tree/master/Two%20Pointers/0392-is-subsequence) |
| [0680-valid-palindrome-ii](https://github.com/BibinSanju/LeetCode/tree/master/Two%20Pointers/0680-valid-palindrome-ii) |
| [0917-reverse-only-letters](https://github.com/BibinSanju/LeetCode/tree/master/Two%20Pointers/0917-reverse-only-letters) |
| [0977-squares-of-a-sorted-array](https://github.com/BibinSanju/LeetCode/tree/master/Two%20Pointers/0977-squares-of-a-sorted-array) |
| [1768-merge-strings-alternately](https://github.com/BibinSanju/LeetCode/tree/master/Two%20Pointers/1768-merge-strings-alternately) |
| [2108-find-first-palindromic-string-in-the-array](https://github.com/BibinSanju/LeetCode/tree/master/Two%20Pointers/2108-find-first-palindromic-string-in-the-array) |
| [4001-aggregate-two-time-series](https://github.com/BibinSanju/LeetCode/tree/master/Two%20Pointers/4001-aggregate-two-time-series) |
## Sliding Window
| Problem |
| ------- |
| [0003-longest-substring-without-repeating-characters](https://github.com/BibinSanju/LeetCode/tree/master/Sliding%20Window/0003-longest-substring-without-repeating-characters) |
| [0209-minimum-size-subarray-sum](https://github.com/BibinSanju/LeetCode/tree/master/Sliding%20Window/0209-minimum-size-subarray-sum) |
| [0219-contains-duplicate-ii](https://github.com/BibinSanju/LeetCode/tree/master/Sliding%20Window/0219-contains-duplicate-ii) |
| [0424-longest-repeating-character-replacement](https://github.com/BibinSanju/LeetCode/tree/master/Sliding%20Window/0424-longest-repeating-character-replacement) |
| [0438-find-all-anagrams-in-a-string](https://github.com/BibinSanju/LeetCode/tree/master/Sliding%20Window/0438-find-all-anagrams-in-a-string) |
| [0567-permutation-in-string](https://github.com/BibinSanju/LeetCode/tree/master/Sliding%20Window/0567-permutation-in-string) |
| [0643-maximum-average-subarray-i](https://github.com/BibinSanju/LeetCode/tree/master/Sliding%20Window/0643-maximum-average-subarray-i) |
| [0904-fruit-into-baskets](https://github.com/BibinSanju/LeetCode/tree/master/Sliding%20Window/0904-fruit-into-baskets) |
| [1004-max-consecutive-ones-iii](https://github.com/BibinSanju/LeetCode/tree/master/Sliding%20Window/1004-max-consecutive-ones-iii) |
| [1343-number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold](https://github.com/BibinSanju/LeetCode/tree/master/Sliding%20Window/1343-number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold) |
| [1456-maximum-number-of-vowels-in-a-substring-of-given-length](https://github.com/BibinSanju/LeetCode/tree/master/Sliding%20Window/1456-maximum-number-of-vowels-in-a-substring-of-given-length) |
| [1652-defuse-the-bomb](https://github.com/BibinSanju/LeetCode/tree/master/Sliding%20Window/1652-defuse-the-bomb) |
| [2379-minimum-recolors-to-get-k-consecutive-black-blocks](https://github.com/BibinSanju/LeetCode/tree/master/Sliding%20Window/2379-minimum-recolors-to-get-k-consecutive-black-blocks) |
| [2461-maximum-sum-of-distinct-subarrays-with-length-k](https://github.com/BibinSanju/LeetCode/tree/master/Sliding%20Window/2461-maximum-sum-of-distinct-subarrays-with-length-k) |
## Prefix Sum and Difference Array
| Problem |
| ------- |
| [0523-continuous-subarray-sum](https://github.com/BibinSanju/LeetCode/tree/master/Prefix%20Sum%20and%20Difference%20Array/0523-continuous-subarray-sum) |
| [0560-subarray-sum-equals-k](https://github.com/BibinSanju/LeetCode/tree/master/Prefix%20Sum%20and%20Difference%20Array/0560-subarray-sum-equals-k) |
| [0974-subarray-sums-divisible-by-k](https://github.com/BibinSanju/LeetCode/tree/master/Prefix%20Sum%20and%20Difference%20Array/0974-subarray-sums-divisible-by-k) |
| [1480-running-sum-of-1d-array](https://github.com/BibinSanju/LeetCode/tree/master/Prefix%20Sum%20and%20Difference%20Array/1480-running-sum-of-1d-array) |
## Stack and Monotonic Stack
| Problem |
| ------- |
| [2104-sum-of-subarray-ranges](https://github.com/BibinSanju/LeetCode/tree/master/Stack%20and%20Monotonic%20Stack/2104-sum-of-subarray-ranges) |
## Binary Search
| Problem |
| ------- |
| [0704-binary-search](https://github.com/BibinSanju/LeetCode/tree/master/Binary%20Search/0704-binary-search) |
| [2529-maximum-count-of-positive-integer-and-negative-integer](https://github.com/BibinSanju/LeetCode/tree/master/Binary%20Search/2529-maximum-count-of-positive-integer-and-negative-integer) |
## Divide and Conquer
| Problem |
| ------- |
| [0004-median-of-two-sorted-arrays](https://github.com/BibinSanju/LeetCode/tree/master/Divide%20and%20Conquer/0004-median-of-two-sorted-arrays) |
| [0108-convert-sorted-array-to-binary-search-tree](https://github.com/BibinSanju/LeetCode/tree/master/Divide%20and%20Conquer/0108-convert-sorted-array-to-binary-search-tree) |
| [0218-the-skyline-problem](https://github.com/BibinSanju/LeetCode/tree/master/Divide%20and%20Conquer/0218-the-skyline-problem) |
| [0912-sort-an-array](https://github.com/BibinSanju/LeetCode/tree/master/Divide%20and%20Conquer/0912-sort-an-array) |
| [4147-sum-of-subarray-extremum-ratios-ii](https://github.com/BibinSanju/LeetCode/tree/master/Divide%20and%20Conquer/4147-sum-of-subarray-extremum-ratios-ii) |
## Linked List
| Problem |
| ------- |
| [0019-remove-nth-node-from-end-of-list](https://github.com/BibinSanju/LeetCode/tree/master/Linked%20List/0019-remove-nth-node-from-end-of-list) |
| [0021-merge-two-sorted-lists](https://github.com/BibinSanju/LeetCode/tree/master/Linked%20List/0021-merge-two-sorted-lists) |
| [0083-remove-duplicates-from-sorted-list](https://github.com/BibinSanju/LeetCode/tree/master/Linked%20List/0083-remove-duplicates-from-sorted-list) |
| [0138-copy-list-with-random-pointer](https://github.com/BibinSanju/LeetCode/tree/master/Linked%20List/0138-copy-list-with-random-pointer) |
| [0141-linked-list-cycle](https://github.com/BibinSanju/LeetCode/tree/master/Linked%20List/0141-linked-list-cycle) |
| [0160-intersection-of-two-linked-lists](https://github.com/BibinSanju/LeetCode/tree/master/Linked%20List/0160-intersection-of-two-linked-lists) |
| [0206-reverse-linked-list](https://github.com/BibinSanju/LeetCode/tree/master/Linked%20List/0206-reverse-linked-list) |
| [0234-palindrome-linked-list](https://github.com/BibinSanju/LeetCode/tree/master/Linked%20List/0234-palindrome-linked-list) |
| [0876-middle-of-the-linked-list](https://github.com/BibinSanju/LeetCode/tree/master/Linked%20List/0876-middle-of-the-linked-list) |
## Trees and BST
| Problem |
| ------- |
| [0102-binary-tree-level-order-traversal](https://github.com/BibinSanju/LeetCode/tree/master/Trees%20and%20BST/0102-binary-tree-level-order-traversal) |
| [0111-minimum-depth-of-binary-tree](https://github.com/BibinSanju/LeetCode/tree/master/Trees%20and%20BST/0111-minimum-depth-of-binary-tree) |
| [0112-path-sum](https://github.com/BibinSanju/LeetCode/tree/master/Trees%20and%20BST/0112-path-sum) |
| [0144-binary-tree-preorder-traversal](https://github.com/BibinSanju/LeetCode/tree/master/Trees%20and%20BST/0144-binary-tree-preorder-traversal) |
## Heap and Priority Queue
| Problem |
| ------- |
| [0347-top-k-frequent-elements](https://github.com/BibinSanju/LeetCode/tree/master/Heap%20and%20Priority%20Queue/0347-top-k-frequent-elements) |
| [4003-minimum-cost-path-with-alternating-directions-iii](https://github.com/BibinSanju/LeetCode/tree/master/Heap%20and%20Priority%20Queue/4003-minimum-cost-path-with-alternating-directions-iii) |
## Backtracking
| Problem |
| ------- |
| [0051-n-queens](https://github.com/BibinSanju/LeetCode/tree/master/Backtracking/0051-n-queens) |
| [0052-n-queens-ii](https://github.com/BibinSanju/LeetCode/tree/master/Backtracking/0052-n-queens-ii) |
| [0078-subsets](https://github.com/BibinSanju/LeetCode/tree/master/Backtracking/0078-subsets) |
| [0980-unique-paths-iii](https://github.com/BibinSanju/LeetCode/tree/master/Backtracking/0980-unique-paths-iii) |
| [4002-count-valid-sequences](https://github.com/BibinSanju/LeetCode/tree/master/Backtracking/4002-count-valid-sequences) |
## Intervals
| Problem |
| ------- |
## Graph DFS and BFS
| Problem |
| ------- |
| [0733-flood-fill](https://github.com/BibinSanju/LeetCode/tree/master/Graph%20DFS%20and%20BFS/0733-flood-fill) |
| [1971-find-if-path-exists-in-graph](https://github.com/BibinSanju/LeetCode/tree/master/Graph%20DFS%20and%20BFS/1971-find-if-path-exists-in-graph) |
## Topological Sort and Dependency Graphs
| Problem |
| ------- |
## Union Find - Disjoint Set Union
| Problem |
| ------- |
## Greedy
| Problem |
| ------- |
| [0055-jump-game](https://github.com/BibinSanju/LeetCode/tree/master/Greedy/0055-jump-game) |
| [0134-gas-station](https://github.com/BibinSanju/LeetCode/tree/master/Greedy/0134-gas-station) |
| [0135-candy](https://github.com/BibinSanju/LeetCode/tree/master/Greedy/0135-candy) |
| [0435-non-overlapping-intervals](https://github.com/BibinSanju/LeetCode/tree/master/Greedy/0435-non-overlapping-intervals) |
| [0452-minimum-number-of-arrows-to-burst-balloons](https://github.com/BibinSanju/LeetCode/tree/master/Greedy/0452-minimum-number-of-arrows-to-burst-balloons) |
| [0455-assign-cookies](https://github.com/BibinSanju/LeetCode/tree/master/Greedy/0455-assign-cookies) |
| [0605-can-place-flowers](https://github.com/BibinSanju/LeetCode/tree/master/Greedy/0605-can-place-flowers) |
| [0646-maximum-length-of-pair-chain](https://github.com/BibinSanju/LeetCode/tree/master/Greedy/0646-maximum-length-of-pair-chain) |
| [0881-boats-to-save-people](https://github.com/BibinSanju/LeetCode/tree/master/Greedy/0881-boats-to-save-people) |
| [4000-largest-integer-with-given-digit-sum](https://github.com/BibinSanju/LeetCode/tree/master/Greedy/4000-largest-integer-with-given-digit-sum) |
## Dynamic Programming
| Problem |
| ------- |
| [0198-house-robber](https://github.com/BibinSanju/LeetCode/tree/master/Dynamic%20Programming/0198-house-robber) |
| [0322-coin-change](https://github.com/BibinSanju/LeetCode/tree/master/Dynamic%20Programming/0322-coin-change) |
| [0338-counting-bits](https://github.com/BibinSanju/LeetCode/tree/master/Dynamic%20Programming/0338-counting-bits) |
| [0375-guess-number-higher-or-lower-ii](https://github.com/BibinSanju/LeetCode/tree/master/Dynamic%20Programming/0375-guess-number-higher-or-lower-ii) |
| [0518-coin-change-ii](https://github.com/BibinSanju/LeetCode/tree/master/Dynamic%20Programming/0518-coin-change-ii) |
| [0746-min-cost-climbing-stairs](https://github.com/BibinSanju/LeetCode/tree/master/Dynamic%20Programming/0746-min-cost-climbing-stairs) |
| [2060-check-if-an-original-string-exists-given-two-encoded-strings](https://github.com/BibinSanju/LeetCode/tree/master/Dynamic%20Programming/2060-check-if-an-original-string-exists-given-two-encoded-strings) |
| [2262-total-appeal-of-a-string](https://github.com/BibinSanju/LeetCode/tree/master/Dynamic%20Programming/2262-total-appeal-of-a-string) |
| [4050-minimum-days-to-score-exactly-n-points](https://github.com/BibinSanju/LeetCode/tree/master/Dynamic%20Programming/4050-minimum-days-to-score-exactly-n-points) |
## Game Theory
| Problem |
| ------- |
| [0292-nim-game](https://github.com/BibinSanju/LeetCode/tree/master/Game%20Theory/0292-nim-game) |
| [0374-guess-number-higher-or-lower](https://github.com/BibinSanju/LeetCode/tree/master/Game%20Theory/0374-guess-number-higher-or-lower) |
| [1927-sum-game](https://github.com/BibinSanju/LeetCode/tree/master/Game%20Theory/1927-sum-game) |
## Trie
| Problem |
| ------- |
| [0014-longest-common-prefix](https://github.com/BibinSanju/LeetCode/tree/master/Trie/0014-longest-common-prefix) |
## Bit Manipulation
| Problem |
| ------- |
| [0136-single-number](https://github.com/BibinSanju/LeetCode/tree/master/Bit%20Manipulation/0136-single-number) |
| [0190-reverse-bits](https://github.com/BibinSanju/LeetCode/tree/master/Bit%20Manipulation/0190-reverse-bits) |
| [0191-number-of-1-bits](https://github.com/BibinSanju/LeetCode/tree/master/Bit%20Manipulation/0191-number-of-1-bits) |
| [0231-power-of-two](https://github.com/BibinSanju/LeetCode/tree/master/Bit%20Manipulation/0231-power-of-two) |
| [0268-missing-number](https://github.com/BibinSanju/LeetCode/tree/master/Bit%20Manipulation/0268-missing-number) |
| [0389-find-the-difference](https://github.com/BibinSanju/LeetCode/tree/master/Bit%20Manipulation/0389-find-the-difference) |
| [0393-utf-8-validation](https://github.com/BibinSanju/LeetCode/tree/master/Bit%20Manipulation/0393-utf-8-validation) |
## Shortest Path and Weighted Graph
| Problem |
| ------- |
## Basic Array and String
| Problem |
| ------- |
| [0043-multiply-strings](https://github.com/BibinSanju/LeetCode/tree/master/Basic%20Array%20and%20String/0043-multiply-strings) |
| [0319-bulb-switcher](https://github.com/BibinSanju/LeetCode/tree/master/Basic%20Array%20and%20String/0319-bulb-switcher) |
| [0414-third-maximum-number](https://github.com/BibinSanju/LeetCode/tree/master/Basic%20Array%20and%20String/0414-third-maximum-number) |
| [0821-shortest-distance-to-a-character](https://github.com/BibinSanju/LeetCode/tree/master/Basic%20Array%20and%20String/0821-shortest-distance-to-a-character) |
| [1295-find-numbers-with-even-number-of-digits](https://github.com/BibinSanju/LeetCode/tree/master/Basic%20Array%20and%20String/1295-find-numbers-with-even-number-of-digits) |
| [1557-minimum-number-of-vertices-to-reach-all-nodes](https://github.com/BibinSanju/LeetCode/tree/master/Basic%20Array%20and%20String/1557-minimum-number-of-vertices-to-reach-all-nodes) |
| [1672-richest-customer-wealth](https://github.com/BibinSanju/LeetCode/tree/master/Basic%20Array%20and%20String/1672-richest-customer-wealth) |
| [1967-number-of-strings-that-appear-as-substrings-in-word](https://github.com/BibinSanju/LeetCode/tree/master/Basic%20Array%20and%20String/1967-number-of-strings-that-appear-as-substrings-in-word) |
| [2798-number-of-employees-who-met-the-target](https://github.com/BibinSanju/LeetCode/tree/master/Basic%20Array%20and%20String/2798-number-of-employees-who-met-the-target) |
| [3658-gcd-of-odd-and-even-sums](https://github.com/BibinSanju/LeetCode/tree/master/Basic%20Array%20and%20String/3658-gcd-of-odd-and-even-sums) |
| [3982-sum-of-integers-with-maximum-digit-range](https://github.com/BibinSanju/LeetCode/tree/master/Basic%20Array%20and%20String/3982-sum-of-integers-with-maximum-digit-range) |
| [3983-subsequence-after-one-replacement](https://github.com/BibinSanju/LeetCode/tree/master/Basic%20Array%20and%20String/3983-subsequence-after-one-replacement) |
| [4048-count-values-with-equally-spaced-occurrences-i](https://github.com/BibinSanju/LeetCode/tree/master/Basic%20Array%20and%20String/4048-count-values-with-equally-spaced-occurrences-i) |
| [4049-count-values-with-equally-spaced-occurrences-ii](https://github.com/BibinSanju/LeetCode/tree/master/Basic%20Array%20and%20String/4049-count-values-with-equally-spaced-occurrences-ii) |
<!---Algorithm Categories End-->
