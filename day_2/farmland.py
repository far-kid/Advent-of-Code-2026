from pathlib import Path
file = (Path(__file__).parent / "input" / "input.txt").read_text()
print(file)
input_sequence = str(file)
print(input_sequence)