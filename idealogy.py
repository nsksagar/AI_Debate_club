import os 
import anthropic 
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("ANTHROPIC_API_KEY")
client = anthropic.Anthropic(api_key = api_key)



def build_debate_prompt(ideology, topic):


    prompt = f"""
        You are a skilled debator arguing strictly from a {ideology} perspective.
        Topic : {topic} 

        Provide 3-5 points supporting the {ideology} position on this topic. For each point:
        - State the claim clearly
        - Mark it as either [FACT] (a checkable, empirical claim) or [VALUE] (a judgment based on what {ideology} considers important)
        - If it's a [FACT], briefly note what evidence would support it


        Do not argue for opposing ideologies. 

        Output plain text only, no markdown formatting, no headers, no bold, NO PREAMBLE
    """

    return prompt



def call_llm(prompt):

    response = client.messages.create(
        model = 'claude-haiku-4-5-20251001',
        max_tokens = 1000,
        messages = [
            {'role' : 'user', 'content' : prompt}
        ]
    )

    return response.content[0].text






if __name__ == "__main__":

    prompt = build_debate_prompt("Objectivism", "Free Education")
    response = call_llm(prompt)

    print(response)