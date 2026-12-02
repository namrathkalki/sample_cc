import re


def is_palindrome(text: str) -> bool:
  cleaned = re.sub(r"[^a-zA-Z0-9]", "", text).lower()
  return cleaned == cleaned[::-1]


# Examples
print(is_palindrome("racecar"))  # True
print(is_palindrome("A man, a plan, a canal: Panama"))  # True
print(is_palindrome("hello"))  # False