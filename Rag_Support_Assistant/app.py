import warnings
warnings.filterwarnings("ignore")
import os
os.environ["HF_HUB_DISABLE_SYMLINKS_WARNING"] = "1"
from ingestion import load_and_process
from graph import build_graph

# Load PDF and create database
print("Loading PDF and creating database...")
load_and_process("data/support.pdf")

# Build graph
graph = build_graph()

print("\n💬 Customer Support Assistant Ready!\n")

# Chat loop
while True:
    query = input("You: ")

    result = graph.invoke({"query": query})

    print("Bot:", result["response"])