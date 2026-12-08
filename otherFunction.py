def vertex_total_words(inputs):
    words = inputs["split"]

    return len(words)

def vertex_longest_word(inputs):
    words = inputs["split"]

    return max(words, key=len)

def vertex_shortest_word(inputs):
    words = inputs["split"]

    return min(words, key=len)

def vertex_unique_words(inputs):
    words = inputs["split"]

    return list(set(words))

def vertex_words_starting_d(inputs):
    words = inputs["split"]

    return [w for w in words if w.startswith("d")]

def vertex_vowel_count(inputs):
    words = inputs["split"]

    vowels = "aeiou"

    return sum(
        1 for w in words
        for ch in w
        if ch in vowels
    )

def vertex_reverse_words(inputs):
    words = inputs["split"]

    return [w[::-1] for w in words]