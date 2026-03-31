def solve_knapsack(items, capacity):
    """
    Computes the 0-1 Knapsack DP table.
    """

    n = len(items)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        weight, value = items[i - 1]
        for j in range(capacity + 1):
            if weight > j:
                dp[i][j] = dp[i - 1][j]
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i - 1][j - weight] + value)
    return dp


def get_selected_items(dp, items, capacity):
    """
    Traces back through the DP table to find chosen items.
    """
    
    selection = []
    i, j = len(items), capacity
    while i > 0:
        weight, value = items[i - 1]
        if j >= weight and dp[i][j] == dp[i - 1][j - weight] + value:
            selection.append(weight)
            j -= weight
        i -= 1
    return selection
