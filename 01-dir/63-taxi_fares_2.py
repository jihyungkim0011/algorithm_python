import heapq


def solution(n, s, a, b, fares):
    answer = 0
    INF = 10 ** 9
    # 0. s, a, b에서 각각 1을 빼서 0~n-1 범위로 맞춘다.
    s, a, b = s - 1, a - 1, b - 1

    # 1. 인접 리스트 graph를 만든다.
    #    - 지점마다 빈 목록을 하나씩 준비한다. (총 n개)
    graph = [[] for _ in range(n)]

    # 2. fares의 각 [c, d, f]에 대해
    #    - c의 목록에 (d, f)를, d의 목록에 (c, f)를 추가한다. (양방향)
    #    - 번호는 각각 1씩 빼서 저장한다.
    for c, d, f in fares:
        graph[d - 1].append((c - 1, f))
        graph[c - 1].append((d - 1, f))

    # 3. 다익스트라 함수 dijkstra(start)를 만든다.
    def dijkstra(start):
        #    3-1. 거리 목록 dist를 만들고 모두 무한대로 채운다.
        #         dist[start]만 0으로 둔다.
        dist = [INF] * n
        dist[start] = 0
        #    3-2. 우선순위 큐(힙)에 (0, start)를 넣는다.
        #         → (지금까지 거리, 지점) 순서로 넣어야 거리가 짧은 것부터 나온다.
        heap = [(0, start)]  # 거리, 노드
        #    3-3. 힙이 빌 때까지 반복한다.
        #         - 힙에서 거리가 가장 짧은 (d, u)를 꺼낸다.
        #         - d가 dist[u]보다 크면, 이미 더 짧은 거리로 처리된 지점이므로
        #           건너뛴다.
        #         - u와 연결된 이웃 (v, w)마다:
        #             새 거리 = d + w
        #             새 거리가 dist[v]보다 작으면
        #               dist[v]를 새 거리로 바꾸고,
        #               힙에 (새 거리, v)를 넣는다.
        #    3-4. dist를 반환한다.
        while heap:
            d, u = heapq.heappop(heap)  # 거리, 노드
            if d > dist[u]:
                continue
            for v, w in graph[u]:  # 노드, 거리
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heapq.heappush(heap, (nd, v))
        return dist

    # 4. 다익스트라를 세 번 실행한다.
    #    - from_s = dijkstra(s)   → s에서 모든 지점까지의 거리
    #    - from_a = dijkstra(a)   → a에서 모든 지점까지의 거리
    #    - from_b = dijkstra(b)   → b에서 모든 지점까지의 거리
    #    (길이 양방향이라 "k에서 a까지" = "a에서 k까지"이므로 이걸로 충분하다.)
    from_s = dijkstra(s)
    from_a = dijkstra(a)
    from_b = dijkstra(b)

    # 5. 답 = 무한대 로 시작한다.
    answer = INF

    # 6. 갈라지는 지점 k를 0부터 n-1까지 하나씩 보면서
    #      비용 = from_s[k] + from_a[k] + from_b[k]
    #      비용이 답보다 작으면 답을 비용으로 바꾼다.
    for k in range(n):
        cost = from_s[k] + from_a[k] + from_b[k]
        if cost < answer:
            answer = cost

    # 7. 답을 반환한다.
    return answer