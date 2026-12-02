string="banana"
# {'b': 1, 'a': 3, 'n': 2}

freq={}
for ch in string:
    if ch in freq:
        freq[ch]=freq[ch]+1
    else:
        freq[ch]=1

print(freq)

# === Revision Notes ===
# Pattern: Hash Map / Frequency Counting
# Method:
#   - Iterates through each character in `string` and increments its count in `freq`
#     (initializing to 1 on first occurrence).
# Time Complexity: O(N) — single pass over N characters with O(1) average dict ops.
# Space Complexity: O(K) — K distinct characters stored in `freq` (O(1) for fixed alphabet).
# ======================