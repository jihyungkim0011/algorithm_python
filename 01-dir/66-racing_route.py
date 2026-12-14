from collections import deque


def solution(board):
    #    북, 동, 남, 서
    dr = [-1, 0, 1, 0]
    dc = [0, 1, 0, -1]

    n = len(board)
    q = deque([])
    INF = float('inf')

    # cost[r][c][비용, 비용, 비용, 비용]
    cost = [[[INF] * 4 for _ in range(n)] for _ in range(n)]

    for w in range(4):
        cost[0][0][w] = 0
        # (r, c, 비용, 방향)
        q.append((0, 0, 0, w))

    while q:
        r, c, d, w = q.popleft()

        if d > cost[r][c][w]:
            continue

        for dir in range(4):
            nr, nc = r + dr[dir], c + dc[dir]
            if not (0 <= nr < n and 0 <= nc < n) or board[nr][nc] == 1:
                continue

            nd = d + 100 + (500 if dir != w else 0)

            if nd < cost[nr][nc][dir]:
                cost[nr][nc][dir] = nd
                q.append((nr, nc, nd, dir))

    answer = min(cost[n - 1][n - 1])
    return answer