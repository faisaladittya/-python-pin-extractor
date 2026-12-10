#  Python PIN Extractor

A Python script that extracts secret numeric PINs from single or multiple multi-line poems.

## How It Works
- Splits each poem into lines using `\n` and iterates through them with `enumerate()`.
- Splits each line into words using `.split()`.
- Checks if a word exists at the current `line_index`:
  - If it exists, appends the length of that word (`len(...)`) to the PIN string.
  - If the line has fewer words than `line_index`, appends `'0'` as padding.
- Collects the generated PIN for every poem in a list and returns the final list.

## Usage
Run the script directly with Python:

```bash
python pin_extractor.py
```
