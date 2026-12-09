
import json
import re
from pathlib import Path
from datetime import datetime
from uuid import uuid4


class ResearchMemory:

    def __init__(self, storage_file=None):

        # Store memory inside the memory folder
        if storage_file is None:
            storage_file = Path(__file__).parent / "research_memory.json"

        self.storage_file = Path(storage_file)

        # Create storage file if it does not exist
        self.storage_file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        if not self.storage_file.exists():
            self._save_data([])

    def _load_data(self):

        # Read previously stored memories
        try:
            with open(self.storage_file, "r", encoding="utf-8") as file:
                return json.load(file)

        except (json.JSONDecodeError, OSError) as error:
            raise RuntimeError(
                f"Could not read memory storage: {error}"
            ) from error

    def _save_data(self, memories):

        # Save memories permanently in JSON format
        with open(self.storage_file, "w", encoding="utf-8") as file:
            json.dump(
                memories,
                file,
                indent=4,
                ensure_ascii=False
            )

    def save_research(self, topic, summary, key_findings, sources=None):

        if not topic.strip():
            raise ValueError("Research topic cannot be empty.")

        memories = self._load_data()

        # Create a new memory record
        memory = {
            "id": str(uuid4()),
            "topic": topic,
            "summary": summary,
            "key_findings": key_findings,
            "sources": sources or [],
            "created_at": datetime.now().isoformat(timespec="seconds")
        }

        memories.append(memory)

        self._save_data(memories)

        return memory

    def get_all_memories(self):

        # Retrieve all stored research
        return self._load_data()

    def search_memory(self, query, limit=5):

        if not query.strip():
            return []

        memories = self._load_data()

        # Convert query into searchable words
        query_words = set(re.findall(r"\w+", query.lower()))

        results = []

        for memory in memories:

            searchable_text = " ".join([
                memory.get("topic", ""),
                memory.get("summary", ""),
                " ".join(memory.get("key_findings", []))
            ]).lower()

            memory_words = set(
                re.findall(r"\w+", searchable_text)
            )

            # Calculate keyword similarity
            score = len(query_words.intersection(memory_words))

            if score > 0:
                results.append((score, memory))

        # Return most relevant memories first
        results.sort(key=lambda item: item[0], reverse=True)

        return [
            memory for score, memory in results[:limit]
        ]


# Test the memory system
if __name__ == "__main__":

    memory = ResearchMemory()

    print("\n===== RESEARCH MEMORY SYSTEM =====")

    # Save sample research
    saved = memory.save_research(
        topic="Artificial Intelligence",
        summary="AI enables machines to perform tasks requiring human intelligence.",
        key_findings=[
            "Machine Learning is a subset of AI.",
            "Deep Learning uses neural networks.",
            "AI is used in healthcare and robotics."
        ],
        sources=[
            "https://en.wikipedia.org/wiki/Artificial_intelligence"
        ]
    )

    print("\nMemory saved successfully!")
    print("Memory ID:", saved["id"])

    # Search previously stored research
    print("\nSearching for: Machine Learning")

    results = memory.search_memory("Machine Learning")

    for result in results:
        print("\nTopic:", result["topic"])
        print("Summary:", result["summary"])

    print("\nTotal stored memories:", len(memory.get_all_memories()))
    print("\n===== MEMORY TEST COMPLETED =====")
