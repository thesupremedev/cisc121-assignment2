def solution(A):
    N = len(A)

    # disc i covers the range from i - A[i] to i + A[i]
    starts = sorted(i - A[i] for i in range(N))
    ends = sorted(i + A[i] for i in range(N))

    count = 0
    ended = 0
    opened = 0

    for start in starts:
        # discs that end before this one starts can't touch it
        # (touching counts, so an end equal to start is kept)
        while ended < N and ends[ended] < start:
            ended += 1

        # this disc meets every disc that opened before it and is still open
        count += opened - ended
        opened += 1

        if count > 10_000_000:
            return -1

    return count


if __name__ == "__main__":
    print(solution([1, 5, 2, 1, 4, 0]))  # 11
