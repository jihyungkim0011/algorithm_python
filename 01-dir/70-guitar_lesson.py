import sys

###
sys.stdin = open("../input.txt")
###

input = sys.stdin.readline
N, M = map(int, input().split())
lectures = list(map(int, input().split()))

# 가능한 블루레이 크기 중 최소를 구하라
# 블루레이 크기가 K일 때 분할 개수가 M일 때, K의 최소를 구하라.

# K의 최소, 최대 잡기
left, right = max(lectures), sum(lectures)
# 반복
while left < right:
    # 중간 값 구하기
    mid = (left + right) // 2
    # 처음부터 더해가면서 K보다 작거나 같은지 확인
    count = 1
    s = 0
    
    for value in lectures:
        if s + value > mid:
            count += 1
            s = 0
        s += value
    
    # print(mid)
    # print(count)

    # 이랬을 때 그룹의 수가 M인지 확인
    # 그룹의 수 <= M -> right = mid
    if count <= M:
        right = mid
    # else -> left = mid + 1
    else:
        left = mid + 1

print(left)