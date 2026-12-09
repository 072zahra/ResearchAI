
from agent.llm import ResearchAI


class ResearchAnalyzer:

    def __init__(self):
        # Initialize our local Ollama LLM
        self.ai = ResearchAI()

    def analyze_content(self, content, topic):

        if not content or not content.strip():
            return "Error: No research content provided."

        # Create the analysis prompt
        prompt = f"""
You are an expert AI research analyst.

Research Topic: {topic}

Analyze the following research material carefully.

RESEARCH MATERIAL:
{content}

Provide your analysis using these sections:

1. EXECUTIVE SUMMARY
Summarize the material in simple and clear language.

2. KEY FINDINGS
Identify the most important findings.

3. IMPORTANT CONCEPTS
Explain the important technical terms and concepts.

4. CRITICAL ANALYSIS
Discuss strengths, weaknesses, and limitations.

5. RESEARCH GAPS
Identify questions or areas that require further research.

6. CONCLUSION
Provide an overall conclusion based on the material.

IMPORTANT:
- Use only information supported by the research material.
- Do not invent facts or statistics.
- Clearly identify missing information.
- Write in a professional research style.
"""

        # Send the prompt to Ollama
        result = self.ai.generate_response(prompt)

        return result


# Test the analyzer independently
if __name__ == "__main__":

    analyzer = ResearchAnalyzer()

    sample_content = """
    Artificial Intelligence is a field of computer science
    that focuses on developing machines capable of performing
    tasks that normally require human intelligence.

    Machine learning is a subset of AI that allows computers
    to learn patterns from data.

    Deep learning uses neural networks with multiple layers
    to process complex information.
    """

    print("\nStarting Research Analysis...\n")

    analysis = analyzer.analyze_content(
        content=sample_content,
        topic="Artificial Intelligence"
    )

    print("\n========== RESEARCH ANALYSIS ==========\n")
    print(analysis)
    print("\n========== ANALYSIS COMPLETED ==========")
