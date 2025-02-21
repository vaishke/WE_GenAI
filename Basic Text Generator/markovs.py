from collections import defaultdict
import random

NONE = '*'
SPACE = ' '

def append_shift_left(existing: tuple, new_entry: any) -> tuple:
    return existing[1:] + (new_entry, )

def build_successor_dict(source: str, chain_length: int) -> str:
    successors = defaultdict(list)
    words = source.split(SPACE)
    prefix = (NONE,) * chain_length
    for word in words:
        successors[prefix] += [word]
        prefix = append_shift_left(prefix, word)
    return successors

def predict_next_word(prefix: tuple[str], successor_dict: dict[str, list[str]]) -> str:
    return random.choice(successor_dict[prefix])

def generate_text(source: str, start: str, word_limit: int, chain_length: int) -> str:
    generated_words = start.split(SPACE)
    prefix = tuple(start.split(SPACE))
    successor_dict = build_successor_dict(source, chain_length)
    for _ in range(word_limit):
        predicted_word = predict_next_word(prefix, successor_dict)
        generated_words.append(predicted_word)
        prefix = append_shift_left(prefix, predicted_word)
    return SPACE.join(generated_words)

def extract_text(filename: str) -> str:
    with open(filename, 'r') as f:
        return f.read().replace('\n', SPACE)

print(generate_text(extract_text('war-and-peace.txt'), "she added,", 50, 2))