## ⚡ Extended Feature: Multi-Algorithm Search Benchmark
To evaluate real-world Data Structure efficiency, the search engine runs every user query across three algorithms simultaneously and logs real-time metrics:

1. **Linear Search (`O(n)`):** Iterates sequentially through an unsorted list. Requires zero preprocessing memory, but comparisons grow linearly with catalog size.
2. **Binary Search (`O(log n)`):** Searches a pre-sorted array by halving the search space on each step. Dramatically reduces comparisons, requiring `O(n log n)` upfront sorting.
3. **Inverted Index / Hash Map (`O(1)`):** Maps tokenized keywords directly to product lists in a dictionary for near-instant lookups, trading higher memory usage (`O(n)`) for constant-time speed.

![Algorithm Benchmark](screenshots/algorithm_benchmark.png)

