import time


# ==========================================
# 1. TRIE (PREFIX TREE) FOR AUTOCOMPLETE
# ==========================================
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False
        self.products = []


class ProductTrie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, product_name):
        node = self.root
        clean_name = str(product_name).strip()
        for char in clean_name.lower():
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end_of_word = True
        if clean_name not in node.products:
            node.products.append(clean_name)

    def autocomplete(self, prefix, limit=5):
        node = self.root
        prefix = str(prefix).lower().strip()
        if not prefix:
            return []

        for char in prefix:
            if char not in node.children:
                return []
            node = node.children[char]

        suggestions = []
        self._dfs(node, suggestions, limit)
        return suggestions

    def _dfs(self, node, suggestions, limit):
        if len(suggestions) >= limit:
            return
        if node.is_end_of_word:
            for item in node.products:
                if len(suggestions) < limit:
                    suggestions.append(item)
        for char in sorted(node.children.keys()):
            self._dfs(node.children[char], suggestions, limit)


# ==========================================
# 2. MULTI-ALGORITHM BENCHMARK ENGINE
# ==========================================
class MarketplaceSearchEngine:
    def __init__(self, products):
        self.products = products
        self.sorted_products = sorted(products, key=lambda x: str(x.get('name', '')).lower())
        self.inverted_index = {}
        self._build_inverted_index()

    def _build_inverted_index(self):
        for product in self.products:
            text = f"{product.get('name', '')} {product.get('category', '')}".lower()
            for word in set(text.split()):
                if word not in self.inverted_index:
                    self.inverted_index[word] = []
                self.inverted_index[word].append(product)

    # Linear Search - O(n)
    def linear_search(self, query):
        start_time = time.perf_counter()
        query = query.lower().strip()
        results = []
        comparisons = 0

        for product in self.products:
            comparisons += 1
            name = str(product.get('name', '')).lower()
            category = str(product.get('category', '')).lower()
            if query in name or query in category:
                results.append(product)

        exec_time = (time.perf_counter() - start_time) * 1000
        return {
            "algorithm": "Linear Search (Array)",
            "complexity": "O(n)",
            "results": results,
            "comparisons": comparisons,
            "time_ms": round(exec_time, 4)
        }

    # Binary Search - O(log n)
    def binary_search(self, query):
        start_time = time.perf_counter()
        query = query.lower().strip()
        results = []
        comparisons = 0

        low = 0
        high = len(self.sorted_products) - 1
        first_match = -1

        while low <= high:
            comparisons += 1
            mid = (low + high) // 2
            mid_name = str(self.sorted_products[mid].get('name', '')).lower()

            if mid_name.startswith(query):
                first_match = mid
                high = mid - 1
            elif mid_name < query:
                low = mid + 1
            else:
                high = mid - 1

        if first_match != -1:
            idx = first_match
            while idx < len(self.sorted_products) and str(self.sorted_products[idx].get('name', '')).lower().startswith(query):
                comparisons += 1
                results.append(self.sorted_products[idx])
                idx += 1

        exec_time = (time.perf_counter() - start_time) * 1000
        return {
            "algorithm": "Binary Search (Sorted Array)",
            "complexity": "O(log n)",
            "results": results,
            "comparisons": comparisons,
            "time_ms": round(exec_time, 4)
        }

    # Inverted Index / Hash Map - O(1)
    def hash_search(self, query):
        start_time = time.perf_counter()
        query = query.lower().strip()
        comparisons = 1

        results = self.inverted_index.get(query, [])

        exec_time = (time.perf_counter() - start_time) * 1000
        return {
            "algorithm": "Inverted Index (Hash Map)",
            "complexity": "O(1)",
            "results": results,
            "comparisons": comparisons,
            "time_ms": round(exec_time, 4)
        }

    def run_benchmark(self, query):
        linear = self.linear_search(query)
        binary = self.binary_search(query)
        hashed = self.hash_search(query)

        return {
            "query": query,
            "total_catalog_size": len(self.products),
            "primary_results": linear["results"],
            "benchmarks": [linear, binary, hashed]
        }


