import os

# The elevator is not broken. Floor 9 keeps leaving a shopping cart again
# in front of its doors, and the elevator reads that as a threat.
LINE = (
    "I stopped between floors because Floor 9 keeps leaving a shopping "
    "cart in front of my doors like a threat."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
