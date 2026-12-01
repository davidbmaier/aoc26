# Advent of Code 2026 in [Velato](https://velato.net)

Just a meme, don't look at the code too closely.

## Setup

```bash
python -m venv venv
source venv/Scripts/activate
python -m pip install -r requirements.txt
```

Clone [VelatoPy](https://github.com/rottytooth/VelatoPy) next to this repository.

Run the following commands from this repo:

- `python generate.py day0`: Generate `output.mid` from `day0.pseudo`
- `python ../VelatoPy/velato.py output.mid -v`: Run the generated output file

## Available pseudocode commands

```plain
starting note [C4]

declare [E3, int]

let [E3, 3]
let [E3, (E3 - 1)]

print ['H']
print [E3]

while [E3 > 0]
end while

if [(E3 == 0)]
else
end if
```
