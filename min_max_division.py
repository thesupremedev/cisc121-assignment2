def blocks_needed(A, limit):
    blocks = 1
    current = 0

    # keep adding to the current block until the next number would go
    # over the limit, then start a new block with that number
    for number in A:
        if current + number > limit:
            blocks += 1
            current = number
        else:
            current += number

    return blocks


def solution(K, M, A):
    # the answer can't be less than the biggest number (it has to fit in
    # some block) or more than the total (one block can hold everything)
    low = max(A)
    high = sum(A)

    # binary search for the smallest limit that needs at most K blocks;
    # using fewer than K is fine because blocks are allowed to be empty
    while low < high:
        mid = (low + high) // 2
        if blocks_needed(A, mid) <= K:
            high = mid
        else:
            low = mid + 1

    return low


if __name__ == "__main__":
    print(solution(3, 5, [2, 1, 5, 1, 2, 2, 2]))  # 6
