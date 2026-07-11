from agents.orchestrator import DataOrchestrator

agent = DataOrchestrator()

result = agent.run(
    "data/raw/sample.csv"
)

print(result["report"])