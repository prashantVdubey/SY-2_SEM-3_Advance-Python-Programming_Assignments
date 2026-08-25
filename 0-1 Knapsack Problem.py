def knapsack_memo(weights, values, n, capacity, memo):
    # Base condition
    if n == 0 or capacity == 0:
        return 0

    # Return already calculated result
    if memo[n][capacity] != -1:
        return memo[n][capacity]

    # If current item is too heavy, exclude it
    if weights[n - 1] > capacity:
        memo[n][capacity] = knapsack_memo(
            weights, values, n - 1, capacity, memo
        )
    else:
        # Include current item
        include = values[n - 1] + knapsack_memo(
            weights,
            values,
            n - 1,
            capacity - weights[n - 1],
            memo
        )

        # Exclude current item
        exclude = knapsack_memo(
            weights,
            values,
            n - 1,
            capacity,
            memo
        )

        # Choose maximum value
        memo[n][capacity] = max(include, exclude)

    return memo[n][capacity]


def knapsack_tabulation(weights, values, capacity):
    n = len(weights)

    # Create DP table
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    # Fill the table
    for i in range(1, n + 1):
        for w in range(1, capacity + 1):

            # Check if item can fit
            if weights[i - 1] <= w:

                # Take the item
                take = values[i - 1] + dp[i - 1][w - weights[i - 1]]

                # Don't take the item
                not_take = dp[i - 1][w]

                # Choose maximum
                dp[i][w] = max(take, not_take)

            else:
                # Item cannot fit
                dp[i][w] = dp[i - 1][w]

    return dp[n][capacity], dp


# Input
weights = [2, 1, 3, 2]
values = [12, 10, 20, 15]
capacity = 5

n = len(weights)

# -------------------------------
# Memoization - Top-Down
# -------------------------------

memo = [[-1] * (capacity + 1) for _ in range(n + 1)]

memo_result = knapsack_memo(
    weights, values, n, capacity, memo
)

# -------------------------------
# Tabulation - Bottom-Up
# -------------------------------

tabulation_result, dp = knapsack_tabulation(
    weights, values, capacity
)

# Output
print("0/1 Knapsack Using Dynamic Programming")
print("---------------------------------------")

print("Weights:", weights)
print("Values:", values)
print("Capacity:", capacity)

print("\nUsing Memoization:", memo_result)
print("Using Tabulation:", tabulation_result)

print("\nDP Table:")
for row in dp:
    print(row)