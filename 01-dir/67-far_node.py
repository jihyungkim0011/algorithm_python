import heapq


def solution(n, edge):
    # 초기화: 인접 리스트 그래프.
    INF = float('inf')
    graph = [[] for _ in range(n)]
    for i, j in edge:
        graph[i - 1].append(j - 1)
        graph[j - 1].append(i - 1)

    # 다익스트라 정의
    def dijkstra(start):
        # dist 정의
        dist = [INF] * n
        dist[start] = 0

        heap = [(0, 0)]  # 거리,노드

        # 힙 반복
        while heap:
            # 힙에서 거리와 노드 꺼내기. d, n
            d, node = heapq.heappop(heap)
            # 거리 d > dist의 값보다 크다면 다음으로 넘김.
            if d > dist[node]:
                continue

            # 노드 탐색
            # 그래프에서 갈 수 있는 간선 탐색
            for u in graph[node]:
                # 거리 계산. 거리가 최소값이면
                nd = d + 1
                if nd < dist[u]:
                    # dist에서 값을 갱신. 힙에 추가.
                    dist[u] = nd
                    heapq.heappush(heap, (nd, u))
        return dist

    # 1 -> n번 노드까지 걸리는 최소 동선 확인.
    from_one = dijkstra(0)
    max_num = max(from_one)

    # 최소 동선 중 가장 큰 값들의 리스트.
    count = 0
    for num in from_one:
        if max_num == num:
            count += 1

    return count