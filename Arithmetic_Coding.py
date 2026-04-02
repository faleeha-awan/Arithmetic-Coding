# arithmetic_coding.py
# A minimal but complete arithmetic coder.
# Alphabet: A (60%), B (30%), C (10%)

# ── Probabilities ──────────────────────────────────────────
PROBS = {'A': 0.6, 'B': 0.3, 'C': 0.1}

# Build cumulative ranges: each symbol owns [low, high) in [0,1)
def build_ranges(probs):
    ranges = {}
    cumulative = 0.0
    for symbol, prob in probs.items():
        ranges[symbol] = (cumulative, cumulative + prob)
        cumulative += prob
    return ranges

RANGES = build_ranges(PROBS)
# RANGES = {'A': (0.0, 0.6), 'B': (0.6, 0.9), 'C': (0.9, 1.0)}


# ── Encoder ────────────────────────────────────────────────
def encode(message: str) -> float:
    low, high = 0.0, 1.0

    for symbol in message:
        sym_low, sym_high = RANGES[symbol]
        range_width = high - low

        # Zoom into this symbol's slice of the current interval
        high = low + range_width * sym_high
        low  = low + range_width * sym_low

        print(f"  After '{symbol}': interval = [{low:.6f}, {high:.6f})")

    # Pick the midpoint of the final interval as our output number
    output = (low + high) / 2
    return output


# ── Decoder ────────────────────────────────────────────────
def decode(value: float, num_symbols: int) -> str:
    message = []

    for _ in range(num_symbols):
        # Find which symbol's range contains our value
        for symbol, (sym_low, sym_high) in RANGES.items():
            if sym_low <= value < sym_high:
                message.append(symbol)
                # Rescale: remove this symbol's contribution
                value = (value - sym_low) / (sym_high - sym_low)
                print(f"  Decoded '{symbol}', rescaled value = {value:.6f}")
                break

    return ''.join(message)


# Run it 
if __name__ == "__main__":
    original = "AB"
    print(f"Encoding '{original}'...")
    code = encode(original)
    print(f"\nEncoded value: {code:.6f}\n")

    print(f"Decoding {code:.6f}...")
    recovered = decode(code, num_symbols=len(original))
    print(f"\nRecovered: '{recovered}'")
    print(f"Match: {original == recovered}")


