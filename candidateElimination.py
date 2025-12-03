def candidate_elimination(training_data):
    num_attributes = len(training_data[0][0])

    # Step 1: Initialize S and G
    S = [['-' for _ in range(num_attributes)]]
    G = [['?' for _ in range(num_attributes)]]

    for x, y in training_data:
        if y == "Yes":
            # Remove inconsistent hypotheses from G
            G = [g for g in G if is_consistent(g, x)]

            # Generalize S
            for s in S[:]:
                if not is_consistent(s, x):
                    S.remove(s)
                    generalizations = min_generalizations(s, x)
                    for h in generalizations:
                        if any(more_general(g, h) for g in G):
                            S.append(h)
            S = remove_more_general(S)

        elif y == "No":
            # Remove hypotheses from S that cover x
            S = [s for s in S if not is_consistent(s, x)]

            # Specialize G
            for g in G[:]:
                if is_consistent(g, x):
                    G.remove(g)
                    specializations = min_specializations(g, x)
                    for h in specializations:
                        if any(more_general(h, s) for s in S):
                            G.append(h)
            G = remove_more_specific(G)

    return S, G


def is_consistent(hypothesis, x):
    return all(h == xi or h == '?' for h, xi in zip(hypothesis, x))


def min_generalizations(h, x):
    return [[xi if hi == '-' else ('?' if hi != xi else hi) for hi, xi in zip(h, x)]]


def min_specializations(h, x):
    specializations = []
    for i in range(len(h)):
        if h[i] == '?':
            for val in ['Sunny', 'Rainy', 'Cold', 'Warm', 'Normal', 'High']:
                if val != x[i]:
                    new_h = h[:]
                    new_h[i] = val
                    specializations.append(new_h)
        elif h[i] != x[i]:
            new_h = h[:]
            new_h[i] = '-'
            specializations.append(new_h)
    return specializations


def more_general(h1, h2):
    return all(h1i == '?' or h1i == h2i for h1i, h2i in zip(h1, h2))


def remove_more_general(hypotheses):
    return [h for h in hypotheses if not any(more_general(h2, h) and h2 != h for h2 in hypotheses)]


def remove_more_specific(hypotheses):
    return [h for h in hypotheses if not any(more_general(h, h2) and h2 != h for h2 in hypotheses)]


# Sample Data
data = [
    (['Sunny', 'Warm', 'Normal'], 'Yes'),
    (['Sunny', 'Cold', 'High'], 'No'),
    (['Rainy', 'Warm', 'High'], 'Yes')
]

# Run the algorithm
S_final, G_final = candidate_elimination(data)

# Print the result
print("\nFinal Specific Hypotheses (S):")
for s in S_final:
    print(" ", s)

print("\nFinal General Hypotheses (G):")
for g in G_final:
    print(" ", g)