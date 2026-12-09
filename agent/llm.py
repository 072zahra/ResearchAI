
import ollama


class ResearchAI:

    def __init__(self, model="llama3.2:3b"):
        self.model = model

    def generate_response(self, prompt):

        try:
            response = ollama.chat(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are ResearchAI, an intelligent "
                            "research assistant. "
                            "Give clear, accurate, and "
                            "well-organized answers."
                        )
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            return response["message"]["content"]

        except Exception as error:
            return f"AI Error: {error}"
