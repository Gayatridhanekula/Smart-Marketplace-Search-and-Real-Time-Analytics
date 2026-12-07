import time


class MarketplaceSearchEngine:
    def __init__(self, products):
        """
        products: list of dicts, e.g., [{'id': 1, 'name': 'Laptop', 'category': 'Electronics', 'price': 999}]
        """
        self.products = products

        # Preprocessing for Binary Search: Sort products alphabetically by lowercase name
        self.sorted_products = sorted(products, key=lambda x: x['name'].lower())

        # Preprocessing for Hash Map (Inverted Index): Map each word to a list of products
        self.inverted_index = {}
        self._build_inverted_index()

    def _build_inverted_index(self):
        for product in self.products:
            # Split product name and category into lowercase keywords
            words = (product['name'] + " " + product['category']).lower().split()
            for word in set(words):  # set() avoids duplicate entries for the same product
                if word not in self.inverted_index:
                    self.inverted_index[word] = []
                self.inverted_index[word].append(product)

    # 1. LINEAR SEARCH - O(n)
    def linear_search(self, query):
        start_time = time.perf_counter()
        query = query.lower().strip()
        results = []
        comparisons = 0

        for product in self.products:
            comparisons += 1
            if query in product['name'].lower() or query in product['category'].lower():
                results.append(product)

        exec_time = (time.perf_counter() - start_time) * 1000  # Convert to milliseconds
        return {
            "algorithm": "Linear Search (Array)",
            "complexity": "O(n)",
            "results": results,
            "comparisons": comparisons,
            "time_ms": round(exec_time, 4)
        }

    # 2. BINARY SEARCH (Prefix match on Product Name) - O(log n)
    def binary_search(self, query):
        start_time = time.perf_counter()
        query = query.lower().strip()
        results = []
        comparisons = 0

        low = 0
        high = len(self.sorted_products) - 1
        first_match = -1

        # Find the first matching prefix using Binary Search
        while low <= high:
            comparisons += 1
            mid = (low + high) // 2
            mid_name = self.sorted_products[mid]['name'].lower()

            if mid_name.startswith(query):
                first_match = mid
                high = mid - 1  # Keep looking left for earlier matches
            elif mid_name < query:
                low = mid + 1
            else:
                high = mid - 1

        # Collect adjacent matches if found
        if first_match != -1:
            idx = first_match
            while idx < len(self.sorted_products) and self.sorted_products[idx]['name'].lower().startswith(query):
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

    # 3. HASH MAP / INVERTED INDEX - O(1) average lookup
    def hash_search(self, query):
        start_time = time.perf_counter()
        query = query.lower().strip()
        comparisons = 1  # Single hash table lookup

        results = self.inverted_index.get(query, [])

        exec_time = (time.perf_counter() - start_time) * 1000
        return {
            "algorithm": "Inverted Index (Hash Map)",
            "complexity": "O(1)",
            "results": results,
            "comparisons": comparisons,
            "time_ms": round(exec_time, 4)
        }

    # RUN ALL THREE SIDE-BY-SIDE
    def run_benchmark(self, query):
        linear = self.linear_search(query)
        binary = self.binary_search(query)
        hashed = self.hash_search(query)

        return {
            "query": query,
            "total_catalog_size": len(self.products),
            "primary_results": linear["results"],  # Use linear results as full substring match display
            "benchmarks": [linear, binary, hashed]
        }
