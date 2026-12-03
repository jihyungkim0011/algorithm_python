import sys
import heapq

###
sys.stdin = open("../input.txt")
###

input = sys.stdin.readline
N, M, X = map(int, input().split())
times = []
for i in range(M):
    times.append(tuple(map(int, input().split())))

# 초기화. INF
INF = 10**9

# 그래프 그리기
graph = [[] for _ in range(N)]
rev_graph = [[] for _ in range(N)]
for s,e,t in times:
    graph[s-1].append((e-1, t))
    rev_graph[e-1].append((s-1, t))

# 다익스트라 정의하기
def dijkstra(start, graph):
    # dist 리스트 정의. 초기화는 INF, 시작점은 0
    # 힙에 (0, start) 넣기.
    dist = [INF] * N
    heap = [(0, start)]
    dist[start] = 0

    # 힙에 데이터 있으면 반복
        # 힙에서 최솟값 빼내기
        # 만약 소요시간이 크면 넘김
    while heap:
        score, node = heapq.heappop(heap)
        if score > dist[node]:
            continue

        # 그래프에서 갈 수 있는 노드 반복
            # 새로운 점수값 계산
            # 점수 값 < 기존 값
            # 힙에 자료 넣기
            # dist 값 업데이트하기
        for n, v in graph[node]:
            nv = v + score

            if nv < dist[n]:
                dist[n] = nv
                heapq.heappush(heap, (nv, n))

    # dist 반환하기
    return dist

# 그래프: a에서 갈 수 있는 노드들
# 역방향: a에 도달할 수 있는 직전 노드들
go = dijkstra(X-1, rev_graph) # i -> X: 역방향 그래프
back = dijkstra(X-1, graph) # X -> i: 원래 그래프

print(max(go[i] + back[i] for i in range(N)))