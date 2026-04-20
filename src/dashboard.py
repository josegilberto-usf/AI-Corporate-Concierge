import streamlit as st
import pandas as pd
import os
from crewai import Agent, Task, Crew, Process

# 1. SET UP THE WEB PAGE
st.set_page_config(page_title="AI Agent Dashboard", page_icon="🤖", layout="wide")
st.title("🤖 Autonomous Corporate Concierge")
st.markdown("### Simulated Multi-Agent Resolution Pipeline")
st.write("This tool spins up a specialized AI data analyst, marketing strategist, and communications specialist to solve a live business problem.")

# 2. API KEY INPUT (Secure way to handle keys)
api_key = st.text_input("Enter your OpenAI API Key to run the simulation:", type="password")

# 3. THE RUN BUTTON
if st.button("Launch AI Team"):
    if not api_key:
        st.error("Please enter an API key first!")
    else:
        # Give the agents the key
        os.environ["OPENAI_API_KEY"] = api_key
        
        # Show a loading spinner while they work
        with st.spinner("Agents are analyzing sales data and drafting a response. This takes about 30 seconds..."):
            
            # --- THE EXACT SAME AGENTS YOU JUST BUILT ---
            researcher = Agent(
                role='Senior Data Analyst',
                goal='Analyze historical concert sales data and identify reasons for the 20% drop in Tampa venue ticket sales.',
                backstory='You are a meticulous data scientist who looks for patterns in ticket sales, weather, and local events.',
                verbose=False, # Turned off terminal spam
                allow_delegation=False
            )

            strategist = Agent(
                role='Marketing Strategist',
                goal='Develop a targeted promotional campaign to counter the sales drop based on the data analysis.',
                backstory='You are a creative marketing genius who knows how to pivot quickly when sales are down. You rely on data to make decisions.',
                verbose=False,
                allow_delegation=False
            )

            writer = Agent(
                role='Corporate Communications Specialist',
                goal='Draft the final internal memo and public social media posts for the new promotional campaign.',
                backstory='You write clear, persuasive, and engaging copy. You take high-level strategy and turn it into actionable emails and tweets.',
                verbose=False,
                allow_delegation=False
            )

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

            concert_crew = Crew(
                agents=[researcher, strategist, writer],
                tasks=[analyze_data_task, create_strategy_task, write_copy_task],
                process=Process.sequential 
            )

            # Kickoff the process!
            final_result = concert_crew.kickoff()
        
        # 4. DISPLAY THE RESULTS ON THE DASHBOARD
        st.success("Simulation Complete! The team has resolved the issue.")
        st.markdown("---")
        st.subheader("Final Output: Internal Memo & Social Media Draft")
        st.write(str(final_result))

        # 5. PERFORMANCE & BUSINESS IMPACT DASHBOARD
        st.markdown("---")
        st.subheader("📊 Business Impact & Performance Metrics")
        
        # Create three columns for high-level KPI metrics
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric(label="Human Execution Time", value="~2.5 Hours")
        with col2:
            st.metric(label="AI Execution Time", value="45 Seconds", delta="-99.5%")
        with col3:
            st.metric(label="Estimated Cost Savings", value="$74.50", delta="Per Task")
            
        st.write("**Efficiency Comparison (Minutes)**")
        
        # Create a simple data frame for the bar chart
        chart_data = pd.DataFrame(
            {
                "Minutes": [150, 0.75]
            },
            index=["Manual Human Workflow", "Autonomous AI Agents"]
        )
        
        # Render the chart
        st.bar_chart(chart_data)