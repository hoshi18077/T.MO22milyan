def solve():
    K1, M, K2, P2, N2 = map(int, input().split())


    if N2 > M:
        print("-1 -1")
        return
    possible_P1 = set()
    possible_N1 = set()


    for A in range(1, max(K1, K2) + 1):
        p2_calc = (K2 - 1) // (M * A) + 1
        n2_calc = ((K2 - 1) % (M * A)) // A + 1

        if p2_calc == P2 and n2_calc == N2:
            p1_calc = (K1 - 1) // (M * A) + 1
            n1_calc = ((K1 - 1) % (M * A)) // A + 1
            possible_P1.add(p1_calc)
            possible_N1.add(n1_calc)

    if not possible_P1:
        print("-1 -1")
    else:
        ans_P1 = possible_P1.pop() if len(possible_P1) == 1 else 0
        ans_N1 = possible_N1.pop() if len(possible_N1) == 1 else 0
        print(ans_P1, ans_N1)


if __name__ == '__main__':
    solve()