def all_nailed(A, B, C, used, size):
    nails = [0] * (size + 1)
    for i in range(used):
        nails[C[i]] = 1

    # prefix[p] is how many nails are at spots 1 to p, so the nails on
    # any plank can be counted in one step
    prefix = [0] * (size + 1)
    for p in range(1, size + 1):
        prefix[p] = prefix[p - 1] + nails[p]

    # plank i is nailed only if at least one nail is between A[i] and B[i]
    for i in range(len(A)):
        if prefix[B[i]] - prefix[A[i] - 1] == 0:
            return False

    return True


def solution(A, B, C):
    size = max(max(B), max(C))

    # if every nail together still misses a plank, no answer exists
    if not all_nailed(A, B, C, len(C), size):
        return -1

    # adding nails never un-nails a plank, so binary search
    # for the smallest number of nails that works
    low = 1
    high = len(C)

    while low < high:
        mid = (low + high) // 2
        if all_nailed(A, B, C, mid, size):
            high = mid
        else:
            low = mid + 1

    return low


if __name__ == "__main__":
    print(solution([1, 4, 5, 8], [4, 5, 9, 10], [4, 6, 7, 10, 2]))  # 4
