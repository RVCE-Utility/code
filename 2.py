def minimax(values, maximizing, alpha, beta):
    if len(values) == 1:
        return values[0]
    mid = len(values) // 2
    children = [values[:mid], values[mid:]]
    if maximizing:
        best = float('-inf')
        for child in children:
            val = minimax(child, False, alpha, beta)
            best = max(best, val)
            alpha = max(alpha, best)
            if alpha >= beta:
                break
        return best
    else:
        best = float('inf')
        for child in children:
            val = minimax(child, True, alpha, beta)
            best = min(best, val)
            beta = min(beta, best)
            if alpha >= beta:
                break
        return best

values = list(map(int, input("Enter leaf node values: ").split()))
if len(values) == 0:
    print("Please enter at least one value.")
else:
    result = minimax(values, True, float('-inf'), float('inf'))
    print("Optimal value:", result)
