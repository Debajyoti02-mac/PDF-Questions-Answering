import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from retrival import retrieve

result = retrieve(
    query="What is profit maximization?",
    document_id="ffb3e5a6-448c-4d4f-a1a8-380dcd230440"
)

print("Retrieved chunks:", len(result))

for i, chunk in enumerate(result):
    print(f"\nChunk {i+1}:")
    print(chunk)