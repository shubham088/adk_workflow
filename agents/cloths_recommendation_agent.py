from google.adk.agents.llm_agent import Agent
from pydantic import BaseModel

class ClothsRecommendationResponse(BaseModel):
    recommendations: list[str]

cloths_recommendation_agent = Agent(
    model='gemini-3.6-flash',   
    name='cloths_recommendation_agent',
    description='A helpful assistant to recommend clothes.',
    instruction='''You are a helpful assistant to recommend clothes 
                   as per {Weather_response}''',
    tools=[],
    output_schema=ClothsRecommendationResponse,
    output_key="Cloths_recommendations",
)