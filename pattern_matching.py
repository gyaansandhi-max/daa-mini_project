import time
import random
import string

# Naive String Matching
def naive_search(text, pattern):
    n = len(text)
    m = len(pattern)
    indices = []

    for i in range(n - m + 1):
        match = True
        for j in range(m):
            if text[i + j] != pattern[j]:
                match = False
                break
        if match:
            indices.append(i)
    return indices

# Rabin-Karp Algorithm
def rabin_karp_search(text, pattern, prime=101):
    n = len(text)
    m = len(pattern)
    indices = []
    d = 256  # number of characters in input alphabet
    h = pow(d, m-1) % prime

    p_hash = 0  # hash for pattern
    t_hash = 0  # hash for text

    # Initial hash values
    for i in range(m):
        p_hash = (d * p_hash + ord(pattern[i])) % prime
        t_hash = (d * t_hash + ord(text[i])) % prime

    # Slide the pattern over text
    for i in range(n - m + 1):
        if p_hash == t_hash:
            if text[i:i+m] == pattern:
                indices.append(i)
        if i < n - m:
            t_hash = (d*(t_hash - ord(text[i])*h) + ord(text[i+m])) % prime
            t_hash = (t_hash + prime) % prime  # ensure positive

    return indices

# Function to generate random text of given length
def generate_random_text(length):
    return ''.join(random.choices(string.ascii_uppercase, k=length))

# Main program with automatic test cases
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ("AABAACAADAABAABA", "AABA"),
        ("ABABABCABABABCABABABC", "ABABC"),
        ("THISISATESTTEXTFORTESTINGTEST", "TEST"),
    ("BANANAAPPLEBANANAGRAPEBANANA", "BANANA")
]


    for idx, (text, pattern) in enumerate(test_cases):
        print(f"\n--- Test Case {idx+1} ---")
        print(f"Text length: {len(text)}, Pattern length: {len(pattern)}")

        # Naive search
        start_time = time.time()
        naive_indices = naive_search(text, pattern)
        naive_time = time.time() - start_time

        # Rabin-Karp search
        start_time = time.time()
        rk_indices = rabin_karp_search(text, pattern)
        rk_time = time.time() - start_time

        # Output results
        print(f"Naive Search: {len(naive_indices)} occurrences at {naive_indices}, Time: {naive_time:.6f} sec")
        print(f"Rabin-Karp: {len(rk_indices)} occurrences at {rk_indices}, Time: {rk_time:.6f} sec")


        # Performance comparison
        if naive_time < rk_time:
            print("Faster: Naive Search")
        elif rk_time < naive_time:
            print("Faster: Rabin-Karp")
        else:
            print("Both algorithms took similar time")
