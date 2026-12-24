# Label rules

## 1. Intents
| Intent | Meaning | Example |
|---|---|---|
| order | Wants to buy | bghit NV-101 |
| availability | Asks if a product is in stock | wach kayn NV-101? |
| price | Asks the product's price | chhal taman NV-101? |
| delivery | Asks about shipping cost, time or city | chhal tawsil l fes? |
| track_order | Asks where the order is | fin wslat commande dyali? |
| confirm | Confirms the order | ah, confirmer |
| cancel_or_return | Wants to cancel or return | bghit nlghi commande |
| other | Anything else | salam |

## 2. Intent rules
1. Look at what the customer is asking about, not at the first word.
2. If there are two intents, keep the highest one:
   cancel_or_return > confirm > order > track_order >
   availability > price > delivery > other
3. Mark these messages with `two_intents: true`.

## 3. Details (BIO tags)
| Detail | What we tag | Example |
|---|---|---|
| PRODUCT | Reference or product name | NV-101, sabat |
| QTY | Number of items | 2, jouj |
| COLOR | Color | noir, bleu ciel |
| SIZE | Size only, not the word "taille" | 42, XL |
| CITY | Delivery city | fes, beni mellal |

`B-` = first word, `I-` = next words of the same detail, `O` = not a detail.

## 4. Unclear cases
| Message | Decision | Why |
|---|---|---|
| wach kayn tawsil l agadir? | delivery | Asks about shipping, not stock |
| bghit n3ref taman NV-101 | price | Asks about the price, not an order |
| bghit jouj NV-101 | jouj = B-QTY | An order with a quantity of 2, written as a word |
