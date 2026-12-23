class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:

        graph = {}

        # Create graph
        for a, b in pairs:
            if a not in graph:
                graph[a] = []
            if b not in graph:
                graph[b] = []

            graph[a].append(b)
            graph[b].append(a)

        visited = set()
        ans = list(s)

        # Find connected components
        for i in range(len(s)):

            if i in visited:
                continue

            stack = [i]
            indices = []
            visited.add(i)

            while stack:
                node = stack.pop()
                indices.append(node)

                for neighbor in graph.get(node, []):

                    if neighbor not in visited:
                        visited.add(neighbor)
                        stack.append(neighbor)

            # Sort indices
            indices.sort()

            # Sort characters
            chars = sorted(s[j] for j in indices)

            # Place sorted characters
            for j in range(len(indices)):
                ans[indices[j]] = chars[j]

        return "".join(ans)