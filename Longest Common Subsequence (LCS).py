def lcs(X, Y):
    m = len(X)
    n = len(Y)

    # Create DP table
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # Fill the DP table
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if X[i - 1] == Y[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    # Find the actual LCS
    i = m
    j = n
    lcs_sequence = []

    while i > 0 and j > 0:
        if X[i - 1] == Y[j - 1]:
            lcs_sequence.append(X[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1

    lcs_sequence.reverse()
    lcs_sequence = ''.join(lcs_sequence)

    return dp[m][n], lcs_sequence, dp


# Input
X = input("Enter first sequence: ")
Y = input("Enter second sequence: ")

# Calculate LCS
length, sequence, dp = lcs(X, Y)

# Output
print("Longest Common Subsequence:", sequence)
print("Length of LCS:", length)

# Display DP Table
print("\nDP Table:")
for row in dp:
    print(row)