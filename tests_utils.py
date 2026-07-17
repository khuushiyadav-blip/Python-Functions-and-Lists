import sys
import os

sys.path.append(os.path.abspath("../src"))

from utils import add_item

items = []

add_item(items, "Apple")

assert "Apple" in items

print("Test passed successfully.")
