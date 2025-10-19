import webbrowser
import json
from random import randint


CARD_COUNT = 25
MAX_COST = 50
MAX_ATTEMPTS = 25


with open("cards.json", "r") as f:
    cards: list[dict] = json.load(f)

for attempt in range(MAX_ATTEMPTS):
    card_pool = cards.copy()
    cost_sum = 0
    card_ids = []
    for _ in range(CARD_COUNT):
        idx = randint(0, len(card_pool) - 1)
        card = card_pool.pop(idx)
        cost_sum += card["cost"]
        card_ids.append(str(card["id"]))
    if cost_sum <= MAX_COST:
        break
else:
    print(f"Failed after {MAX_ATTEMPTS} attempts")
    exit(-1)

deck_url = "https://friendsvsfriends.help/?deck=" + ".".join(card_ids)
print(deck_url)
webbrowser.open(deck_url)
