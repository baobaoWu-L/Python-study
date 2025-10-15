class Graph:
    def __init__(self, directed=False):
        self.adj_list = {}  # 邻接表: v -> [(neighbor, weight), ...]
        self.directed = directed

    def add_vertex(self, v):
        if v not in self.adj_list:
            self.adj_list[v] = []

    def add_edge(self, u, v, weight=1):
        # 确保两个点都在图里
        self.add_vertex(u)
        self.add_vertex(v)
        # 添加边
        self.adj_list[u].append((v, weight))
        if not self.directed:  # 无向图需要加反向边
            self.adj_list[v].append((u, weight))

    def remove_edge(self, u, v):
        if u in self.adj_list:
            self.adj_list[u] = [(node, w) for node, w in self.adj_list[u] if node != v]
        if not self.directed and v in self.adj_list:
            self.adj_list[v] = [(node, w) for node, w in self.adj_list[v] if node != u]

    def get_neighbors(self, v):
        return self.adj_list.get(v, [])

    # 上面都需要看明白，主要是字典/列表/元组的操作
    # ========== 基础算法 ==========

    def bfs(self, start):
        """
        宽度优先搜索（无权最短边数路径的基础）。
        返回: (order, parent)
          - order: 按访问顺序的顶点列表
          - parent: BFS树父指针字典，start 的 parent 为 None
        """
        from collections import deque
        if start not in self.adj_list:
            return [], {}
        visited = set([start])
        parent = {start: None}
        order = []
        q = deque([start])

        while q:
            u = q.popleft()
            order.append(u)
            for v, _w in self.adj_list[u]:
                if v not in visited:
                    visited.add(v)
                    parent[v] = u
                    q.append(v)
        return order, parent

    def dfs(self, start):
        """
        深度优先搜索（递归版）。
        返回: (order, parent)
        """
        if start not in self.adj_list:
            return [], {}
        visited = set()
        order = []
        parent = {start: None}

        def _dfs(u):
            visited.add(u)
            order.append(u)
            for v, _w in self.adj_list[u]:
                if v not in visited:
                    parent[v] = u
                    _dfs(v)

        _dfs(start)
        return order, parent

    # ========== 最小生成树 (仅无向图) ==========

    def _unique_undirected_edges(self):
        """
        将邻接表转换为无向边集合，去重并对多重边保留最小权。
        返回: [(u, v, w), ...] 其中 u < v
        """
        if self.directed:
            raise ValueError("MST 只适用于无向图。")
        best = {}
        for u, nbrs in self.adj_list.items():
            for v, w in nbrs:
                a, b = (u, v) if u <= v else (v, u)
                key = (a, b)
                if a == b:
                    continue  # 忽略自环（生成树中不需要）
                if key not in best or w < best[key]:
                    best[key] = w
        return [(a, b, w) for (a, b), w in best.items()]

    def mst_kruskal(self):
        """
        Kruskal 最小生成树。
        返回: (edges, total_weight)
          - edges: [(u, v, w), ...] 组成的 MST 边集合
          - total_weight: 总权值
        """
        edges = self._unique_undirected_edges()
        # 并查集
        parent = {}
        rank = {}

        def find(x):
            parent.setdefault(x, x)
            rank.setdefault(x, 0)
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            rx, ry = find(x), find(y)
            if rx == ry:
                return False
            if rank[rx] < rank[ry]:
                parent[rx] = ry
            elif rank[rx] > rank[ry]:
                parent[ry] = rx
            else:
                parent[ry] = rx
                rank[rx] += 1
            return True

        # 所有顶点初始化到并查集中
        for v in self.adj_list.keys():
            parent[v] = v
            rank[v] = 0

        # 按权值排序后逐边尝试
        edges.sort(key=lambda e: e[2])
        mst = []
        total = 0
        for u, v, w in edges:
            if union(u, v):
                mst.append((u, v, w))
                total += w

        # 检查连通性：生成树应含 |V|-1 条边（或返回生成森林）
        return mst, total

    def mst_prim(self, start=None):
        """
        Prim 最小生成树（使用最小堆）。
        返回: (edges, total_weight)
        """
        import heapq
        if self.directed:
            raise ValueError("MST 只适用于无向图。")
        if not self.adj_list:
            return [], 0

        # 允许起点为空时，任取一个顶点作为起点
        if start is None:
            start = next(iter(self.adj_list))
        if start not in self.adj_list:
            return [], 0

        visited = set([start])
        heap = []
        for v, w in self.adj_list[start]:
            heapq.heappush(heap, (w, start, v))

        mst = []
        total = 0

        while heap and len(visited) < len(self.adj_list):
            w, u, v = heapq.heappop(heap)
            if v in visited:
                continue
            visited.add(v)
            mst.append((u, v, w))
            total += w
            for x, wx in self.adj_list[v]:
                if x not in visited:
                    heapq.heappush(heap, (wx, v, x))

        # 若图不连通，这里返回的是生成森林的一部分（以 start 的连通分量为主）
        return mst, total


g = Graph(directed=False)
g.add_edge("A", "B", 1)
g.add_edge("A", "C", 1)
g.add_edge("B", "D", 1)
g.add_edge("C", "D", 1)
g.add_edge("C", "E", 1)

order_bfs, parent_bfs = g.bfs("A")
order_dfs, parent_dfs = g.dfs("A")

mst_k, total_k = g.mst_kruskal()
mst_p, total_p = g.mst_prim("A")