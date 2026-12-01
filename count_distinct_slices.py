def solution(M, A):
    N = len(A)
    # seen[v] is True while v is inside the window A[back..front]
    seen = [False] * (M + 1)

    back = 0
    total = 0

    for front in range(N):
        # A[front] is already in the window, so move back forward
        # until the earlier copy is gone
        while seen[A[front]]:
            seen[A[back]] = False
            back += 1

        seen[A[front]] = True

        # each slice from back..front up to front..front has no repeats,
        # which adds front - back + 1 new distinct slices
        total += front - back + 1

        if total > 1_000_000_000:
            return 1_000_000_000

    return total


if __name__ == "__main__":
    print(solution(6, [3, 4, 5, 5, 2]))  # 9
