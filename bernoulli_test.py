import bernoulli as np

# Probability of success
p = 0.3

# Generate 10 Bernoulli trials
bernoulli_trials = np.random.binomial(n=1, p=p, size=10)

print("Bernoulli trials:", bernoulli_trials)
