import random

num_simulations = 10000

# Map of words in the deck. Number is how many times that word appears in the
# deck.
words = {
    'light': 4,
    'house': 4,
    'sun': 4,
    'dog': 4,
    'corn': 4,
    'candy': 4,
    'hot': 4,
    'pot': 4,
    'tea': 4,
    'cup': 4,
    'cake': 4,
    'flower': 4
}

# List of compound words.
compound_words = [
    ('light', 'house'),
    ('sun', 'flower'),
    ('sun', 'light'),
    ('dog', 'house'),
    ('corn', 'dog'),
    ('hot', 'dog'),
    ('hot', 'pot'),
    ('candy', 'corn'),
    ('candy', 'house'),
    ('flower', 'pot'),
    ('tea', 'pot'),
    ('tea', 'house'),
    ('tea', 'cup'),
    ('tea', 'cake'),
    ('cup', 'cake')
]


# Validates that a given word exists or throws an error.
def validate_word_exists(word: str):
  if word not in words:
    raise ValueError(f"Word '{word}' not found in the deck of words.")


# Create a lookup map for compound words.
compound_words_map: dict[str, set[str]] = {}
for word1, word2 in compound_words:
  validate_word_exists(word1)
  validate_word_exists(word2)

  # Add forward mapping: word1 -> word2
  if word1 not in compound_words_map:
    compound_words_map[word1] = set()
  compound_words_map[word1].add(word2)

  # Add backward mapping: word2 -> word1
  if word2 not in compound_words_map:
    compound_words_map[word2] = set()
  compound_words_map[word2].add(word1)

print(compound_words_map)

# Create deck of cards.
deck: list[str] = []
for word, count in words.items():
  for _ in range(count):
    deck.append(word)

print(deck)


total_cards_to_compound_word = 0
compound_word_found_count = 0
compound_word_not_found_count = 0
max_pile_height = 1

for _ in range(num_simulations):
  # Shuffle deck.
  random.shuffle(deck)

  i = 1
  pile_height = 1
  compound_word_found = False
  while i < len(deck):
    # "Add" current card to pile.
    pile_height += 1

    # We found a compound word, end the simulation.
    if deck[i-1] in compound_words_map and deck[i] in compound_words_map[deck[i-1]]:
      compound_word_found = True
      if pile_height > max_pile_height:
        max_pile_height = pile_height
      break

    i += 1

  if compound_word_found:
    compound_word_found_count += 1
    total_cards_to_compound_word += pile_height
  else:
    # It's possible that a compound word wasn't found at all before the deck ran out.
    compound_word_not_found_count += 1

if compound_word_found_count > 0:
  average_cards = total_cards_to_compound_word / compound_word_found_count
  print(
      f"Average cards to place before seeing compound word: {average_cards:.2f}")
else:
  print("No compound words were found in any simulation.")

print(
    f"Number of times compound word wasn't found: {compound_word_not_found_count}")
print(f"Largest pile before compound word: {max_pile_height}")
