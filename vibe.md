Here is a deck of cards:
light
house
sun
dog
corn
candy
hot
pot
tea
cup
cake
flower

The cards are shuffled and handed to 2 players. Each player takes turns placing
cards face up on pile in front of them. If the card that is placed down can
be combined with the previously placed card to create a compound word, the first
player to slap the deck wins, and the losing player needs to add the pile of
cards to their hand. Repeat until there is a player with no more cards.

For example, if `light` is placed on the pile, and the next placed card is
`house`, this creates a compound word `lighthouse`. Compound words can be formed
in reverse as well. For example if `cake` is placed, then `cup`, this forms the
compound word `cupcake` and the pile needs to be slapped.

Here is the definitive list of compound words. The format will be
`prefix: postfix1, postfix2, postfix3, etc..`
light: house
sun: flower, light
dog: house
corn: dog
hot: dog, pot
candy: corn, house
flower: pot
tea: pot, house, cup, cake
cup: cake

I want create a program to simulate playing with the above deck of cards to
measure how likely it is to run into a compound word when piling cards.

Please help me finish this code in `main.py`:
```
# Measure the average number of cards to place before seeing a compound word.
i = 1
pile_height = 1
while i < len(deck):
  # We found a compound word.
  if deck[i] in compound_words_map[deck[i-1]]:
  else:
```