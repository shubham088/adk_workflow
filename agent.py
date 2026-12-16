from google.adk.agents.llm_agent import Agent
from google.adk.workflow import JoinNode
from .weather import weather_check
from google.adk import Workflow
from .agents.cloths_recommendation_agent import cloths_recommendation_agent
from .agents.food_recommendation_agent import food_recommendation_agent 
from pydantic import BaseModel

class WeatherResponse(BaseModel):
    temperature: float
    condition: str
    humidity: float
    wind_speed: float

front_agent = Agent(
    model='gemini-3.6-flash',
    name='front_agent',
    description='A helpful assistant to check weather details .',
    instruction='''You are a helful assistant to check weather details. You should ask user to mention place name so that
                   you can provide correct weather details.''',
    tools=[weather_check],
    output_schema=WeatherResponse,
    output_key="Weather_response", 
)


final_agent = Agent(
    model = 'gemini-3.6-flash',
    name = 'final_agent',
    description = 'A helpful assistant to recommend clothes and food based on weather details.',
    instruction = '''You are a helpful assistant to recommend clothes and food based on weather details. 
                     You should provide recommendations based on {Weather_response}''',

)


########## workflow setup ##########

join = JoinNode(name='join_node')

root_agent = Workflow(
    name = 'root_agent',
    edges = [ 
        ('START', front_agent),
        (front_agent, (food_recommendation_agent, cloths_recommendation_agent), join),
        (join, final_agent),
    ]
)