def solution(k, num, links):
    # k개 그룹으로 나누고, 그룹의 최대 인원의 최솟값 찾기
    # 최대 인원이 L일 때 최소 몇개 그룹이 필요한가

    # 루트 찾기.
    # has_parent 리스트 만들기
    n = len(num)
    has_parent = [False] * n
    for l, r in links:
        if l != -1:
            has_parent[l] = True
        if r != -1:
            has_parent[r] = True
    root = has_parent.index(False)

    # print(root)

    # 최대 인원 L 선정
    # 루트에서부터 dfs 탐색.
    # k + 왼 + 오 <= L: 자르지 않는다. 합한다. cuts += 0
    # k + 작은 쪽 <= L: 큰쪽을 자른다. (cuts +1)
    # k + 왼/오 둘다 크다: 둘다 자른다.(cuts +2)

    # 그룹 카운트는 자른 수에 +1 을 한다.
    def count_groups(limit):
        cuts = 0

        def dfs(node):
            nonlocal cuts

            if node == -1:
                return 0

            l, r = links[node]
            left_num = dfs(l)
            right_num = dfs(r)

            if num[node] + left_num + right_num <= limit:
                return num[node] + left_num + right_num
            if num[node] + min(left_num, right_num) <= limit:
                cuts += 1
                return num[node] + min(left_num, right_num)

            cuts += 2
            return num[node]

        dfs(root)

        return cuts + 1

    # 이분 탐색
    # L에 따른 이분 탐색
    lo, hi = min(num), sum(num)
    while lo < hi:
        mid = (lo + hi) // 2
        if count_groups(mid) <= k:
            hi = mid
        else:
            lo = mid + 1
    return lo