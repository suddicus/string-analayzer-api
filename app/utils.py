import hashlib
import re

def is_palindrome(s: str) -> bool:
    """Check if a string is a palindrome (case-insensitive)."""
    cleaned = re.sub(r'[^a-zA-Z]', '', s.lower())
    return cleaned == cleaned[::-1]

def count_unique_characters(s: str) -> int:
    """Count unique characters in a string."""
    return len(set(s.lower()))

def generate_sha256_hash(s: str) -> str:
    """Generate SHA-256 hash of a string."""
    return hashlib.sha256(s.encode('utf-8')).hexdigest()

def count_words(s: str) -> int:
    """Count words in a string."""
    return len(s.split())

def get_character_frequency(s: str) -> dict:
    """Create a character frequency map."""
    frequency = {}
    for char in s.lower():
        if char.isalnum():
            frequency[char] = frequency.get(char, 0) + 1
    return frequency