
from research.planner import ResearchPlanner
from research.search import WebSearch
from research.extractor import WebExtractor
from research.analyzer import ResearchAnalyzer
from research.report_generator import ResearchReportGenerator
from memory.memory_manager import ResearchMemory


class ResearchAgent:

    def __init__(self):

        print("\nInitializing ResearchAI Agent...\n")

        # Initialize all research modules
        self.planner = ResearchPlanner()
        self.searcher = WebSearch(max_results=5)
        self.extractor = WebExtractor()
        self.analyzer = ResearchAnalyzer()
        self.report_generator = ResearchReportGenerator()
        self.memory = ResearchMemory()

        print("All modules initialized successfully!\n")

    def conduct_research(self, topic):

        if not topic or not topic.strip():
            print("Please enter a valid research topic.")
            return None

        topic = topic.strip()

        print("\n===================================")
        print("       RESEARCHAI AGENT")
        print("===================================")
        print(f"\nResearch Topic: {topic}")

        # STEP 1: Create research plan
        print("\n[1/6] Creating Research Plan...")

        plan = self.planner.create_plan(topic)

        print("\nResearch Plan:")
        print(plan)

        # STEP 2: Search the web
        print("\n[2/6] Searching the Web...")

        sources = self.searcher.search_web(topic)

        if not sources:
            print("No research sources found.")
            return None

        print(f"Found {len(sources)} sources.")

        # STEP 3: Extract webpage content
        print("\n[3/6] Extracting Web Content...")

        extracted_documents = []
        successful_sources = []

        for index, source in enumerate(sources, start=1):

            url = source.get("url")

            if not url:
                continue

            print(f"Extracting source {index}: {url}")

            try:
                document = self.extractor.extract_content(url)

                if document and document.get("content"):

                    extracted_documents.append(
                        document["content"]
                    )

                    successful_sources.append({
                        "title": document.get(
                            "title",
                            source.get("title", "Untitled")
                        ),
                        "url": document.get("url", url),
                        "description": source.get(
                            "description",
                            "Research source"
                        )
                    })

            except Exception as error:
                print(f"Extraction failed: {error}")

        if not extracted_documents:
            print("Could not extract content from any source.")
            return None

        print(
            f"Successfully extracted "
            f"{len(extracted_documents)} sources."
        )

        # STEP 4: Analyze collected information
        print("\n[4/6] Analyzing Research Material...")

        research_content = "\n\n".join(
            extracted_documents
        )

        analysis = self.analyzer.analyze_content(
            content=research_content,
            topic=topic
        )

        print("\nResearch Analysis Completed!")

        # STEP 5: Save research in memory
        print("\n[5/6] Saving Research Memory...")

        # Extract bullet-point findings from the analysis
        findings = []

        for line in analysis.splitlines():

            cleaned_line = line.strip()

            if cleaned_line.startswith(("-", "*", "•")):
                finding = cleaned_line.lstrip("-*• ").strip()

                if finding:
                    findings.append(finding)

        try:
            self.memory.save_research(
                topic=topic,
                summary=analysis,
                key_findings=findings,
                sources=[
                    source["url"]
                    for source in successful_sources
                ]
            )

            print("Research saved successfully!")

        except Exception as error:
            print(f"Memory saving failed: {error}")

        # STEP 6: Generate research report
        print("\n[6/6] Generating Research Report...")

        report = self.report_generator.generate_report(
            topic=topic,
            plan=plan,
            sources=successful_sources,
            analysis=analysis
        )

        filepath = self.report_generator.save_report(
            report=report,
            topic=topic
        )

        print("\n===================================")
        print("       RESEARCH COMPLETED")
        print("===================================")

        print(f"\nTopic: {topic}")
        print(f"Sources: {len(successful_sources)}")
        print(f"Report: {filepath}")

        return filepath


# Main program
if __name__ == "__main__":

    agent = ResearchAgent()

    print("\nWelcome to ResearchAI!")

    while True:

        topic = input(
            "\nEnter a research topic (or type 'exit'): "
        )

        if topic.strip().lower() == "exit":
            print("\nThank you for using ResearchAI!")
            break

        agent.conduct_research(topic)
