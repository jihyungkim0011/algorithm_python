def solution(n, s, a, b, fares):
    answer = 0
    INF = 10 ** 9
    s, a, b = s - 1, a - 1, b - 1

    # 1. n×n 크기의 거리 표 dist를 만든다.
    #    - 자기 자신으로 가는 거리(dist[i][i])는 0
    #    - 나머지는 모두 "무한대"(아주 큰 수)로 채운다.
    dist = [[INF] * n for _ in range(n)]
    for i in range(n):
        dist[i][i] = 0

    # 2. fares의 각 [c, d, f]에 대해
    #    - dist[c][d] = f, dist[d][c] = f 로 기록한다. (양방향)
    for c, d, f in fares:
        dist[c - 1][d - 1] = f
        dist[d - 1][c - 1] = f
    # print(dist)

    # 3. 플로이드-워셜 실행:
    #    경유지 k를 1부터 n까지 하나씩 고르고,
    #      모든 출발지 i, 모든 도착지 j에 대해
    #        "i에서 k를 거쳐 j로 가는 비용"이 지금 dist[i][j]보다 작으면
    #        dist[i][j]를 그 값으로 갱신한다.
    for k in range(n):
        dk = dist[k]
        for i in range(n):
            di = dist[i]
            ik = di[k]
            if ik == INF:
                continue
            for j in range(n):
                cost = ik + dk[j]
                if cost < di[j]:
                    di[j] = cost

    # 4. 답 = 무한대 로 시작한다.
    answer = INF

    # 5. 갈라지는 지점 k를 1부터 n까지 하나씩 보면서
    #      비용 = dist[s][k] + dist[k][a] + dist[k][b]
    #      비용이 답보다 작으면 답을 비용으로 바꾼다.
    for k in range(n):
        result = dist[s][k] + dist[k][a] + dist[k][b]
        if result < answer:
            answer = result

    # 6. 답을 반환한다.
    return answer