#!/usr/bin/env python3
"""Hangman solver — frequency-based letter guessing. Zero deps."""
from collections import Counter

def load_words(path="/usr/share/dict/words"):
    try:
        with open(path) as f: return [w.strip().lower() for w in f if w.strip().isalpha()]
    except: return ["python","hangman","computer","algorithm","programming"]

def filter_words(words, pattern, guessed):
    def matches(word):
        if len(word) != len(pattern): return False
        for w, p in zip(word, pattern):
            if p != '_' and w != p: return False
            if p == '_' and w in guessed: return False
        return True
    return [w for w in words if matches(w)]

def best_guess(words, guessed):
    counts = Counter()
    for w in words:
        for c in set(w):
            if c not in guessed: counts[c] += 1
    return counts.most_common(1)[0][0] if counts else None

def play(secret, words=None):
    if words is None: words = load_words()
    pattern = ['_'] * len(secret); guessed = set(); attempts = 0
    while '_' in pattern and attempts < 10:
        candidates = filter_words(words, pattern, guessed)
        guess = best_guess(candidates, guessed)
        if not guess: break
        guessed.add(guess); attempts += 1
        if guess in secret:
            for i, c in enumerate(secret):
                if c == guess: pattern[i] = c
    return ''.join(pattern), attempts, '_' not in pattern

def test():
    result, attempts, won = play("python")
    assert won, f"Failed to solve 'python' in {attempts} attempts: {result}"
    r2, a2, w2 = play("algorithm")
    assert w2, f"Failed 'algorithm': {r2}"
    print(f"Solved 'python' in {attempts} guesses")
    print(f"Solved 'algorithm' in {a2} guesses")
    print("All tests passed!")

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1: print(play(sys.argv[1].lower()))
    else: test()
