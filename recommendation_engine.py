from collections import deque


class ProductRecommendationGraph:
    def __init__(self, products):
        """
        Builds a Weighted Undirected Graph using an Adjacency List.
        Nodes: Product IDs (or names if ID is missing)
        Edges: Similarity weight based on Category and Price proximity
        """
        self.products = {}
        self.adj_list = {}

        for idx, item in enumerate(products):
            pid = str(item.get('id', idx))
            self.products[pid] = item
            self.adj_list[pid] = {}

        self._build_similarity_graph()

    @staticmethod
    def _calculate_similarity(p1, p2):
        weight = 0
        cat1 = str(p1.get('category', '')).lower().strip()
        cat2 = str(p2.get('category', '')).lower().strip()
        if cat1 and cat1 == cat2:
            weight += 5

        try:
            price1 = float(p1.get('price', 0))
            price2 = float(p2.get('price', 0))
            if price1 > 0 and abs(price1 - price2) <= (0.25 * price1):
                weight += 3
        except ValueError:
            pass

        return weight

    def _build_similarity_graph(self):
        pids = list(self.products.keys())
        n = len(pids)
        for i in range(n):
            for j in range(i + 1, n):
                u, v = pids[i], pids[j]
                weight = self._calculate_similarity(self.products[u], self.products[v])
                if weight > 0:
                    self.adj_list[u][v] = weight
                    self.adj_list[v][u] = weight

    def get_recommendations(self, target_product_name, top_k=4):
        """
        Traverses the graph using BFS to find the closest related products
        sorted by highest edge weight. Time Complexity: O(V + E)
        """
        target_id = None
        target_clean = str(target_product_name).lower().strip()

        for pid, item in self.products.items():
            if target_clean in str(item.get('name', '')).lower():
                target_id = pid
                break

        if not target_id or target_id not in self.adj_list:
            return []

        visited = {target_id}
        queue = deque([target_id])
        scored_neighbors = []

        while queue and len(scored_neighbors) < top_k * 2:
            current = queue.popleft()
            for neighbor_id, weight in self.adj_list[current].items():
                if neighbor_id not in visited:
                    visited.add(neighbor_id)
                    queue.append(neighbor_id)
                    scored_neighbors.append((weight, self.products[neighbor_id]))

        scored_neighbors.sort(key=lambda x: x[0], reverse=True)
        return [item for _, item in scored_neighbors[:top_k]]
