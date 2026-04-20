import os
from crewai import Agent, Task, Crew, Process

# 1. SET YOUR API KEY HERE
os.environ["OPENAI_API_KEY"] = "Secret-API-Key-Here" # <-- REPLACE THIS WITH YOUR KEY OR USE A .env FILE

# 2. DEFINE THE AI EMPLOYEES (AGENTS)
researcher = Agent(
    role='Senior Data Analyst',
    goal='Analyze historical concert sales data and identify reasons for the 20% drop in Tampa venue ticket sales.',
    backstory='You are a meticulous data scientist who looks for patterns in ticket sales, weather, and local events.',
    verbose=True,
    allow_delegation=False
)

strategist = Agent(
    role='Marketing Strategist',
    goal='Develop a targeted promotional campaign to counter the sales drop based on the data analysis.',
    backstory='You are a creative marketing genius who knows how to pivot quickly when sales are down. You rely on data to make decisions.',
    verbose=True,
    allow_delegation=False
)

writer = Agent(
    role='Corporate Communications Specialist',
    goal='Draft the final internal memo and public social media posts for the new promotional campaign.',
    backstory='You write clear, persuasive, and engaging copy. You take high-level strategy and turn it into actionable emails and tweets.',
    verbose=True,
    allow_delegation=False
)

# 3. DEFINE THEIR TASKS
analyze_data_task = Task(
    description='Review the recent Tampa venue ticket sales. Assume a local major league sports game was scheduled on the same night. Outline how this impacts our target demographic.',
    expected_output='A brief 3-point summary of why sales are down.',
    agent=researcher
)

create_strategy_task = Task(
    description='Using the researcher analysis, create a "Game Day Pivot" discount strategy to attract fans to the concert after the sports game ends.',
    expected_output='A bulleted list of 3 strategic marketing actions to take.',
    agent=strategist
)

write_copy_task = Task(
    description='Using the strategy, write a short internal email to the sales team explaining the pivot, and draft one promotional tweet.',
    expected_output='One professional email draft and one engaging tweet.',
    agent=writer
)

# 4. ASSEMBLE THE CREW AND RUN THE SIMULATION
concert_crew = Crew(
    agents=[researcher, strategist, writer],
    tasks=[analyze_data_task, create_strategy_task, write_copy_task],
    process=Process.sequential 
)

print("Starting the Autonomous Concierge Simulation...\n")
result = concert_crew.kickoff()

print("\n######################")
print("FINAL RESULT FROM THE CREW:")
print("######################\n")
print(result)