def solution(A):
    N = len(A)
    # after sorting, A[x] <= A[y] <= A[z], so only A[x] + A[y] > A[z]
    # needs checking; the other two triangle conditions are always true
    A.sort()

    count = 0

    for x in range(N):
        z = x + 2
        for y in range(x + 1, N):
            # the third side has to come after y
            if z < y + 1:
                z = y + 1

            # A[y] only grows, so z never needs to move back
            while z < N and A[x] + A[y] > A[z]:
                z += 1

            # every index from y + 1 to z - 1 makes a triangle with x and y
            count += z - y - 1

    return count


if __name__ == "__main__":
    print(solution([10, 2, 5, 1, 8, 12]))  # 4
    print(solution([1, 1, 1]))             # 1
