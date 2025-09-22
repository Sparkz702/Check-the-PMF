from scipy.stats import binom

# Parameters
n = 10   # number of coin flips
p = 0.5  # probability of heads

# Calculate probabilities for k = 2, 3, 4
prob = sum(binom.pmf(k, n, p) for k in range(2, 5))

print("Probability of getting between 2 and 4 heads:", prob)
