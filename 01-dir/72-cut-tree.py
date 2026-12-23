import sys

###
sys.stdin = open("../input.txt")
###

input = sys.stdin.readline
N, M = map(int, input().split())
trees = list(map(int, input().split()))

# M 미터의 나무를 집에 가져가야 한다. - H의 최댓값은?
# H 탐색하여 M 미터인지 확인한다. -> H의 최댓값을 구한다. left

def cut_trees(trees, H):
    timber = []
    for tree in trees:
        if tree > H:
            rest = tree - H
            timber.append(rest)
    return timber

# H의 최대, 최소값 지정
left, right = 0, max(trees)
# 반복
while left <= right:
    # mid 계산
    mid = (left + right) // 2

    # 나무를 잘라서 가져갈 수 있는 나무의 길이 계산 
    answer = cut_trees(trees, mid)
    m = sum(answer)

    # if 가져갈 수 있는 나무 >= M: left를 수정(최댓값 찾기)
    if m >= M:
        save = mid
        left = mid + 1
    # else: right 수정
    else:
        right = mid - 1

print(save)

