from itertools import combinations


def solution(places):
    answer = []
    
    # 맨해튼 거리 3 이상들은 의미 없음. 
    # 맨해튼 거리 2 이하에 대해서 서치. 
    # 중간에 칸막이로 막혀있는가? - 1
    # 빈 테이블만 있는가? - 0
    
    def determine(ppl, place):
        for x, y in combinations(ppl, 2):
            r1,c1 = x
            r2,c2 = y
            d = abs(r1 - r2) + abs(c1 - c2)
            
            if d == 1:
                return 0
            if d == 2:
                if abs(r1 - r2) == 1:
                    if place[r1][c2] == 'O' or place[r2][c1] == 'O':
                        return 0
                    
                if abs(r1- r2) == 2:
                    if place[(r1+r2)//2][c1] == 'O':
                        return 0
                elif abs(c1 - c2) == 2:
                    if place[r1][(c1+c2)//2] == 'O':
                        return 0
        return 1
    
    # 대기실 탐색 
    for place in places:
        ppl = []
        # 대기실 내 응시자 자리 - 리스트에 저장
        for i in range(5):
            for j in range(5):
                if place[i][j] == 'P':
                    ppl.append((i, j))
        
        # answer에 append(0 또는 1)
        flag = determine(ppl, place)
        answer.append(flag)
        # 대기실 탐색 종료
    return answer