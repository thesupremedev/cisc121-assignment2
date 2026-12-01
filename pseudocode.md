# Assignment 2 – Pseudocode

## 6. CountTriangles
```
FUNCTION CountTriangles(A)
    N = length(A)
    sort A from smallest to largest

    count = 0

    FOR x = 0 TO N - 1
        z = x + 2
        FOR y = x + 1 TO N - 1
            IF z < y + 1
                z = y + 1

            WHILE z < N AND A[x] + A[y] > A[z]
                z = z + 1

            count = count + (z - y - 1)

    RETURN count
```

## 7. NumberOfDiscIntersections
```
FUNCTION NumberOfDiscIntersections(A)
    N = length(A)

    starts = list of (i - A[i]) for every disc, sorted
    ends = list of (i + A[i]) for every disc, sorted

    count = 0
    ended = 0
    opened = 0

    FOR EACH start in starts
        WHILE ended < N AND ends[ended] < start
            ended = ended + 1

        count = count + (opened - ended)
        opened = opened + 1

        IF count > 10,000,000
            RETURN -1

    RETURN count
```

## 8. MinMaxDivision
```
FUNCTION BlocksNeeded(A, limit)
    blocks = 1
    current = 0

    FOR EACH number in A
        IF current + number > limit
            blocks = blocks + 1
            current = number
        ELSE
            current = current + number

    RETURN blocks


FUNCTION MinMaxDivision(K, M, A)
    low = max(A)
    high = sum(A)

    WHILE low < high
        mid = (low + high) // 2
        IF BlocksNeeded(A, mid) <= K
            high = mid
        ELSE
            low = mid + 1

    RETURN low
```

## 9. NailingPlanks
```
FUNCTION AllNailed(A, B, C, used, size)
    nails = list of (size + 1) zeros
    FOR i = 0 TO used - 1
        nails[C[i]] = 1

    prefix = list of (size + 1) zeros
    FOR p = 1 TO size
        prefix[p] = prefix[p - 1] + nails[p]

    FOR i = 0 TO length(A) - 1
        IF prefix[B[i]] - prefix[A[i] - 1] = 0
            RETURN FALSE

    RETURN TRUE


FUNCTION NailingPlanks(A, B, C)
    size = max(max(B), max(C))

    IF NOT AllNailed(A, B, C, length(C), size)
        RETURN -1

    low = 1
    high = length(C)

    WHILE low < high
        mid = (low + high) // 2
        IF AllNailed(A, B, C, mid, size)
            high = mid
        ELSE
            low = mid + 1

    RETURN low
```

## 10. CountDistinctSlices
```
FUNCTION CountDistinctSlices(M, A)
    N = length(A)
    seen = list of (M + 1) FALSE values

    back = 0
    total = 0

    FOR front = 0 TO N - 1
        WHILE seen[A[front]]
            seen[A[back]] = FALSE
            back = back + 1

        seen[A[front]] = TRUE
        total = total + (front - back + 1)

        IF total > 1,000,000,000
            RETURN 1,000,000,000

    RETURN total
```
