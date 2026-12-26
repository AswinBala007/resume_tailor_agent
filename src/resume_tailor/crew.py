from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
import datetime as dt


@CrewBase
class ResumeTailor():
    """ResumeTailor crew"""

    agents: list[BaseAgent]
    tasks: list[Task]

    @agent
    def resume_tailor(self) -> Agent:
        return Agent(
            config=self.agents_config['resume_tailor'], # type: ignore[index]
            verbose=True
        )
    
    @task
    def tailor_resume_task(self) -> Task:
        time =  dt.time()
        return Task(
            config=self.tasks_config['tailor_resume_task'], # type: ignore[index]
            output_file=f'output/JD_{time.isoformat("auto")}_resume.md'
        )

    @crew
    def crew(self) -> Crew:
        """Creates the ResumeTailor crew"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
