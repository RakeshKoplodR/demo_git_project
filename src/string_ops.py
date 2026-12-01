import re

class String_Ops:

    def reverse_string(self, text: str) -> str:
        return text[::-1]


    def is_palindrome(self, text: str) -> bool:
        cleaned = re.sub(r"[^a-zA-Z0-9]", "", text).lower()
        return cleaned == cleaned[::-1]


    def count_vowels(self, text: str) -> int:
        vowels = set("aeiouAEIOU")
        return sum(1 for char in text if char in vowels)


    def to_title_case(self, text: str) -> str:
        return " ".join(word.capitalize() for word in text.strip().split())


    def slugify(self, text: str) -> str:
        cleaned = re.sub(r"[^a-zA-Z0-9\s-]", "", text).strip().lower()
        return re.sub(r"[\s_-]+", "-", cleaned)


    def truncate_string(self, text: str, max_length: int) -> str:
        if max_length < 0:
            raise ValueError("max_length cannot be negative.")
        if len(text) <= max_length:
            return text
        if max_length <= 3:
            return text[:max_length]
        return text[: max_length - 3] + "..."
