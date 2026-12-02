import sys
import heapq

###
sys.stdin = open("../input.txt")
###

input = sys.stdin.readline
V, E = map(int, input().split())
start = int(input())
scores = [] # u, v, w
for i in range(E):
    tup = tuple(map(int, input().split()))
    scores.append(tup)
# print(scores)

INF = 10**9
graph = [[] for _ in range(V)]
for u,v,w in scores:
    graph[u-1].append((v-1, w))
    # graph[v-1].append((u-1, w))

def dijkstra(start_node):
    dist = [INF] * V
    dist[start_node] = 0
    heap = [(0, start_node)] # 점수, 노드

    while heap:
        score, node = heapq.heappop(heap)

        if score > dist[node]:
            continue

        for next_node, next_score in graph[node]:
            nc = next_score + score
            if nc < dist[next_node]:
                dist[next_node] = nc
                heapq.heappush(heap, (nc, next_node))

    return dist

from_start = dijkstra(start-1)

for i in range(V):
    print(from_start[i] if from_start[i] != INF else "INF")
