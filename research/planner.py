
from agent.llm import ResearchAI


class ResearchPlanner:

    def __init__(self):
        self.ai = ResearchAI()

    def create_plan(self, topic):

        prompt = f"""
        You are an expert research planner.

        Create a detailed research plan for this topic:

        {topic}

        Divide the topic into 6 smaller research questions.

        Each question should cover a different aspect
        of the main topic.

        Return the result as a numbered list.

        Do not write the full research report.
        Only create the research plan.
        """

        plan = self.ai.generate_response(prompt)

        return plan


# Test the planner
if __name__ == "__main__":

    planner = ResearchPlanner()

    topic = "Impact of AI on Cybersecurity"

    result = planner.create_plan(topic)

    print("\n===== RESEARCH PLAN =====\n")
    print(result)
