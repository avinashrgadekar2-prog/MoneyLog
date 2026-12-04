# Script formula (measured from the on-screen captions of all 17 videos)

Source: 1684 burned-in captions read by OCR on every frame, then voted across frames and cleaned. Total words: 4,125. The audio was not transcribed (no speech model could be downloaded), so this is the on-screen caption text, which is how the narration is shown.

## 1. Delivery numbers

| metric | n | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|---|
| Words per video | 17 | 245.529 | 32.318 | 201.0 | 208.8 | 235.0 | 285.6 | 316.0 |
| Words per minute | 17 | 157.447 | 6.753 | 144.3 | 148.82 | 158.5 | 166.2 | 170.4 |
| Captions per video | 17 | 99.059 | 14.346 | 78.0 | 83.8 | 93.0 | 121.2 | 126.0 |
| Words per caption | 17 | 2.485 | 0.135 | 2.23 | 2.292 | 2.54 | 2.628 | 2.65 |
| Caption on screen, median (s) | 17 | 0.791 | 0.07 | 0.625 | 0.717 | 0.792 | 0.875 | 0.876 |
| Gap between captions, median (s) | 17 | 0.103 | 0.021 | 0.083 | 0.083 | 0.084 | 0.125 | 0.125 |
| % of runtime with a caption | 17 | 86.512 | 2.351 | 82.9 | 84.12 | 85.9 | 90.76 | 91.3 |
| First caption appears (s) | 17 | 0.103 | 0.025 | 0.083 | 0.083 | 0.083 | 0.125 | 0.167 |
| Sentences per video | 17 | 31.176 | 8.726 | 16.0 | 17.0 | 32.0 | 42.4 | 44.0 |
| Words per sentence, mean | 17 | 8.501 | 2.548 | 5.41 | 6.256 | 7.73 | 12.802 | 14.71 |
| Questions per video | 17 | 0.647 | 1.081 | 0.0 | 0.0 | 0.0 | 2.0 | 4.0 |
| Exclamations per video | 17 | 0.529 | 0.696 | 0.0 | 0.0 | 0.0 | 1.4 | 2.0 |
| Numerals per video | 17 | 2.824 | 2.093 | 0.0 | 0.6 | 3.0 | 5.4 | 7.0 |
| Caption entrance, frames to full size | 17 | 0.765 | 0.546 | 0.0 | 0.0 | 1.0 | 1.0 | 2.0 |
| Caption height (px) | 17 | 71.529 | 6.154 | 63.0 | 65.0 | 70.0 | 79.4 | 80.0 |
| Caption centre, % from top | 17 | 79.929 | 1.218 | 78.2 | 78.56 | 79.95 | 81.58 | 82.8 |
| Caption centre, % from left | 17 | 49.947 | 0.047 | 49.9 | 49.9 | 49.95 | 50.0 | 50.0 |
| Mean OCR confidence | 17 | 94.5 | 0.647 | 92.9 | 93.7 | 94.6 | 95.1 | 95.2 |
| Silence after last caption (s) | 17 | 0.861 | 0.775 | 0.083 | 0.084 | 0.668 | 1.943 | 2.916 |
| Caption on screen, pooled (s) | 1684 | 0.825 | 0.318 | 0.083 | 0.43 | 0.792 | 1.25 | 2.294 |

| words on screen at once | % of captions |
|---|---|
| 1 | 7.4% |
| 2 | 47.4% |
| 3 | 35.7% |
| 4 | 8.8% |
| 5 | 0.7% |
| 6 | 0.0% |

## 2. Sentences

| metric | n | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|---|
| Sentence length, pooled (words) | 530 | 7.875 | 5.522 | 1.0 | 2.0 | 6.5 | 15.0 | 38.0 |
| First sentence (words) | 17 | 15.118 | 5.166 | 8.0 | 10.6 | 13.0 | 21.0 | 30.0 |
| Last sentence (words) | 17 | 10.353 | 5.368 | 2.0 | 4.6 | 10.0 | 18.0 | 23.0 |

| sentence length (words) | % of sentences |
|---|---|
| 1-3 | 19.1% |
| 4-6 | 30.9% |
| 7-10 | 24.7% |
| 11-15 | 15.5% |
| 16+ | 9.8% |

| sentence starts with | sentences | % |
|---|---|---|
| The | 83 | 15.7% |
| He | 70 | 13.2% |
| Then | 22 | 4.2% |
| She | 18 | 3.4% |
| A | 16 | 3.0% |
| So | 16 | 3.0% |
| And | 16 | 3.0% |
| They | 11 | 2.1% |
| But | 10 | 1.9% |
| His | 10 | 1.9% |
| Now | 9 | 1.7% |
| He's | 9 | 1.7% |
| It | 8 | 1.5% |
| Her | 8 | 1.5% |
| One | 7 | 1.3% |
| It's | 6 | 1.1% |
| Frank | 6 | 1.1% |
| For | 5 | 0.9% |
| Three | 5 | 0.9% |
| No | 5 | 0.9% |

## 3. Voice

| pronoun | % of all words |
|---|---|
| he | 2.93 |
| his | 1.92 |
| him | 1.45 |
| she | 0.9 |
| her | 1.14 |
| they | 0.68 |
| you | 0.29 |
| i | 0.05 |
| we | 0.0 |

Tense, from every verb right after he/she/it/they: **113 present** ("he tells") vs **34 past** ("he told"). That is **76.9% present tense**. The stories are told in the historical present.

| connective | count | per 100 words |
|---|---|---|
| but | 28 | 0.68 |
| so | 27 | 0.65 |
| then | 30 | 0.73 |
| now | 18 | 0.44 |
| until | 4 | 0.1 |
| because | 1 | 0.02 |
| and | 118 | 2.86 |
| when | 4 | 0.1 |
| while | 3 | 0.07 |
| after | 4 | 0.1 |
| just | 13 | 0.32 |
| only | 14 | 0.34 |
| even | 5 | 0.12 |
| still | 4 | 0.1 |

| most frequent content word | count |
|---|---|
| one | 33 |
| out | 28 |
| man | 22 |
| years | 20 |
| now | 18 |
| old | 18 |
| he's | 17 |
| every | 17 |
| back | 15 |
| over | 15 |
| only | 14 |
| into | 14 |
| two | 14 |
| right | 13 |
| just | 13 |
| day | 13 |
| gold | 13 |
| boy | 12 |
| money | 12 |
| people | 12 |
| it's | 11 |
| days | 11 |
| down | 11 |
| emperor | 10 |
| whole | 10 |
| too | 10 |
| later | 10 |
| walks | 10 |
| all | 10 |
| can't | 10 |

## 4. Structure markers (position as % of runtime)

| metric | n | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|---|
| First "But" (% runtime) | 9 | 44.144 | 22.73 | 16.0 | 21.12 | 38.5 | 77.82 | 84.3 |
| First numeral (% runtime) | 15 | 21.12 | 25.598 | 0.7 | 2.28 | 9.4 | 51.64 | 97.1 |
| First question (% runtime) | 7 | 45.314 | 26.774 | 11.4 | 14.34 | 38.5 | 77.68 | 79.9 |

First word of the first sentence: {'He': 8, "He's": 2, 'She': 2, 'A': 1, 'They': 1, 'The': 1, 'Six': 1, 'One': 1}. First sentences that open on a pronoun plus a present-tense action ("He jumps…", "He's standing…"): 9/17.

Videos with a "But" turn: 9/17. With a numeral: 15/17. With a question: 7/17.

## 5. Titles

| metric | n | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|---|
| Title length (words) | 17 | 6.529 | 0.776 | 5.0 | 5.6 | 7.0 | 7.0 | 8.0 |

First word of title: {'He': 5, 'How': 5, 'The': 3, 'History': 1, 'She': 1, 'They': 1, 'Why': 1}. Titles with a numeral: 3/17. Titles with a superlative or absolute (Most, Youngest, Smartest, Dumbest, First, Impossible, Whole, Millions): 9/17.

## 6. Opening and closing line of every video (verbatim OCR)

| # | title | first sentence | last sentence |
|---|---|---|---|
| 01 | He Built The Monster That Killed Him | A wild horse charges at the young emperor, and a poor stable boy jumps in and stops it to thank him. | The next day, he crowns himself Emperor and his family rules the Empire for the next 190 years. |
| 02 | He Burned Alive To Save 400 Strangers | He's standing in fire on a speeding train and he refuses to jump behind him. | A year later, his wife and little son stand before the President of India to receive the medal he earned with his life. |
| 03 | He Paid To Feed His Killers | He's being dragged toward a pit full of starving hunting dogs. | He lets every one of them go free. |
| 04 | He Planted Flowers For His Blind Wife | He spent two years planting thousands of flowers for a wife who can't see a single one. | He couldn't fix her eyes, so he gave her a reason to go outside. |
| 05 | He Scammed The Wrong Cowboy | He jumps out of a moving train and a cowboy jumps right after. | He never walks out. |
| 06 | History's Most Shameless Gold Digger | She turned down princes and kings, then handed a scrap of paper to a penniless manipulator, asking him to marry her. | She walked away from him. |
| 07 | How 22 Orphans Saved Millions of Lives | He cuts a crying 3 year olds arm with a tiny blade. | It crossed the world in the arms of brave little orphans. |
| 08 | How a Chinese Spy Destroyed An Empire | They couldn't beat an empire with an army, so they trained a village girl to destroy it with love. | Xi Shi. |
| 09 | How A Whole Town Got Away With Murder | He shoots a 70 year old grocer in the neck over some candy. | 45 years later, not one person has ever been charged. |
| 10 | How He Became California's First Millionaire | He bought every shovel in town, but there's nothing to dig His store is packed with pans and pickaxes that nobody is buying Everyone in town thinks he's going crazy. | It was in selling the tools to find it. |
| 11 | How He Won the Impossible Medal Twice | He walks straight toward a gunman while everyone else runs the other way. | His name was Dan Stockwell. |
| 12 | She Ate Toothpaste for 39 Days | She squeezes a tiny bit of toothpaste onto her tongue. | She loses her toes and 40 pounds, but they both survive. |
| 13 | The Most Dangerous Man Is A Dad | He jumps onto a stranger's yacht and smashes his shoulder into the door. | But the most dangerous man on that dock was a dad. |
| 14 | The World's Youngest Soldier of WWII | The youngest soldier of World War Two, is only six years old. | He lost his whole family to the war and found a new one in the middle of it. |
| 15 | They Sent Divers Into A Desert Mine | He taps on the rock again and again. | I'm going back to the mine. |
| 16 | Why Millions Cheer A Real Killer | Six men ride up to the farm and shoot a man dead. | Those guns were bought to bury his father's killers. |
| 17 | The Smartest Man on Earth's Dumbest Mistake | One of the smartest men on earth, is about to lose a fortune over one dumb decision. | Calculate the motion of the stars, but not the madness of people. |

