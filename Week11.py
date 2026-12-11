from functools import reduce

passwords = ["Hello123", "abc", "Password1", "12345", "CyberSecure"]

# Convert all passwords to lowercase using map + lambda
normalized = list(map(lambda p: p.lower(), passwords))

# Keep only strong passwords (length >= 8) using filter + lambda
strong_passwords = list(filter(lambda p: len(p) >= 8, normalized))

# Calculate total length using reduce + lambda
total_length = reduce(lambda a, b: a + len(b), strong_passwords, 0)

# Compute average length
avg_length = total_length / len(strong_passwords) if strong_passwords else 0

print("Strong passwords:", strong_passwords)
print("Average length:", avg_length)

l