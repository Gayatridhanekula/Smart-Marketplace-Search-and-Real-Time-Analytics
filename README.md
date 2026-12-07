# Smart Marketplace Search and Real-Time Analytics

A full-stack Python and Flask e-commerce search, recommendation, and performance-benchmarking platform built for **Algorithms for Data Structures**. The application demonstrates how different data structures impact query latency, comparison counts, and memory usage in real time.

## 🚀 Key DSA Features
1. **Live Autocomplete (`ProductTrie`):** Uses a **Prefix Tree (Trie)** with Depth-First Search (DFS) to predict product names as the user types in \(O(L)\) time.
2. **Multi-Algorithm Search Benchmark (`MarketplaceSearchEngine`):** Runs every search query simultaneously across three structures and logs real-time execution times (ms) and comparison counts:
   * **Linear Search (`O(n)`):** Baseline sequential scan over an unsorted array.
   * **Binary Search (`O(\log n)`):** Prefix search over a pre-sorted array (`O(n \log n)` startup preprocessing).
   * **Inverted Index (`O(1)`):** Tokenized keyword-to-product Hash Map lookup.
3. **Graph-Based Product Recommendations (`ProductRecommendationGraph`):** Models products as vertices and category/price similarity as weighted edges in an **Adjacency List**, using **Breadth-First Search (BFS)** to recommend related items.

## 📊 Time & Space Complexity Summary

| Feature | Data Structure / Algorithm | Time Complexity (Query) | Preprocessing Time | Space Complexity |
| :--- | :--- | :--- | :--- | :--- |
| **Autocomplete** | Trie (Prefix Tree) + DFS | \(O(L)\) | \(O(N \cdot L)\) | \(O(N \cdot L)\) |
| **Baseline Search** | Unsorted Array (Linear Search) | \(O(n)\) | \(O(1)\) | \(O(1)\) |
| **Prefix Search** | Sorted Array (Binary Search) | \(O(\log n)\) | \(O(n \log n)\) | \(O(n)\) |
| **Keyword Lookup** | Hash Map (Inverted Index) | \(O(1)\) avg | \(O(N \cdot W)\) | \(O(N \cdot W)\) |
| **Recommendations** | Weighted Graph + BFS | \(O(V + E)\) | \(O(V^2)\) | \(O(V + E)\) |

*(Where \(N\) = number of products, \(L\) = length of search string, \(W\) = average words per product, \(V\) = vertices, \(E\) = edges.)*

## 🛠️ Installation & Usage
1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd Smart-Marketplace-Search-and-Real-Time-Analytics
   ```
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Start the Flask server:**
   ```bash
   python app.py
   ```
4. Open `http://127.0.0` in your browser.
