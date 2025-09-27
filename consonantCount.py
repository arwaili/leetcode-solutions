def consonantCount(s):
    vowels = "aeiou"
    count = 0
    for c in s.lower():
        if c.isalpha() and c not in vowels:
            count += 1
    return count
