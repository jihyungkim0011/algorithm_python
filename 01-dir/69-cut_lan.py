import sys

###
sys.stdin = open("../input.txt")
###

input = sys.stdin.readline
K, N = map(int, input().split())
cables = [int(input()) for _ in range(K)]

# K개 랜선을 잘라서 N개의 같은 길이의 랜선
# 센티 단위 정수
# 최대 랜선의 길이를 구하라
# => 랜선 길이를 이분 탐색하여 N개로 나뉘는지 확인한다.

left, right = 1, max(cables) + 1
while left < right:
    mid = (left + right) // 2
    count = sum(cable // mid for cable in cables)

    if count >= N: # 랜선 개수 N 이상인 경우에 늘린다
        left = mid + 1
    else:
        right = mid

print(left - 1)