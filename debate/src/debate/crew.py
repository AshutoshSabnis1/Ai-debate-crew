import os
from pathlib import Path
import yaml

from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task


@CrewBase
class Debate():
    """Debate crew"""

    # these were your config path strings; we resolve relative to this file
    agents_config_path = 'config/agents.yaml'
    tasks_config_path = 'config/tasks.yaml'

    def __init__(self):
        # Resolve config files relative to this module (src/debate/)
        agents_path = Path(__file__).parent / "config" / "agents.yaml"
        tasks_path = Path(__file__).parent / "config" / "tasks.yaml"

        if not agents_path.exists():
            raise FileNotFoundError(f"agents config not found at {agents_path}")
        if not tasks_path.exists():
            raise FileNotFoundError(f"tasks config not found at {tasks_path}")

        with open(agents_path, 'r', encoding='utf-8') as f:
            self.agents_config = yaml.safe_load(f)

        with open(tasks_path, 'r', encoding='utf-8') as f:
            self.tasks_config = yaml.safe_load(f)

        # ensure output directory exists (relative to src/debate/)
        out_dir = Path(__file__).parent / "output"
        out_dir.mkdir(parents=True, exist_ok=True)

    # existing agents
    @agent
    def debater(self) -> Agent:
        return Agent(
            config=self.agents_config['debater'],
            verbose=True
        )

    @agent
    def judge(self) -> Agent:
        return Agent(
            config=self.agents_config['judge'],
            verbose=True
        )

    # NEW: researcher agent so tasks that reference "researcher" resolve
    @agent
    def researcher(self) -> Agent:
        return Agent(
            config=self.agents_config['researcher'],
            verbose=True
        )

    @task
    def propose(self) -> Task:
        return Task(
            config=self.tasks_config['propose'],
        )

    @task
    def oppose(self) -> Task:
        return Task(
            config=self.tasks_config['oppose'],
        )

    @task
    def decide(self) -> Task:
        return Task(
            config=self.tasks_config['decide'],
        )

    @crew
    def crew(self) -> Crew:
        """Creates the Debate crew"""

        return Crew(
            agents=self.agents,  # created by the @agent decorator
            tasks=self.tasks,    # created by the @task decorator
            process=Process.sequential,
            verbose=True,
        )
