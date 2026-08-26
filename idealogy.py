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

        Provide exactly 2 points supporting the {ideology} position on this topic. For each point:
        - State the claim clearly
        - Mark it as either [FACT] (a checkable, empirical claim) or [VALUE] (a judgment based on what {ideology} considers important)
        - If it's a [FACT], briefly note what evidence would support it

        Format each point EXACTLY like this, on a single line where possible:
        CLAIM 1: <claim text here>
        TYPE: [FACT] 
        <some explanation, no more than one line> 

        CLAIM 2: <claim text here>
        TYPE: [VALUE]
        <some explanation, no more than one line>


        Do not argue for opposing ideologies. 

        Output plain text only, no markdown formatting, no headers, no bold, NO PREAMBLE
    """

    return prompt


def format_debate_history(debate_history):
    """Turns the list of past turns into one readable string for the prompt."""
    formatted_blocks = []
    for turn in debate_history:
        block = f"{turn['ideology']} argued:\n{turn['text']}"
        formatted_blocks.append(block)
    return "\n\n".join(formatted_blocks)


def build_response_prompt(ideology, topic, debate_history):
    history_text = format_debate_history(debate_history)

    response_prompt = f"""
        You are a skilled debator arguing strictly from a/an {ideology} perspective.

        Topic: {topic}

        Here is the full debate so far:
        {history_text}

        You may counter specific claims made by ANY debater above, or make a new point — responding is not compulsory. If you disagree with a specific claim, name which debater and claim (e.g. "Socialism's Claim 2") and explain why, from your ideology's perspective. If you genuinely agree with a point, say so and explain why — you are not required to argue in opposition to every claim.

        You can provide at most two points:

        - State the claim clearly
        - Mark it as either [FACT] (a checkable, empirical claim) or [VALUE] (a judgment based on what {ideology} considers important)
        - If it's a [FACT], briefly note what evidence would support it

        Format each point EXACTLY like this, on a single line where possible:
        CLAIM 1: <claim text here>
        TYPE: [FACT]
        <some explanation, no more than one line>

        CLAIM 2: <claim text here>
        TYPE: [VALUE]
        <some explanation, no more than one line>

        Do not argue for opposing ideologies.

        Output plain text only, no markdown formatting, no headers, no bold, NO PREAMBLE
    """
    return response_prompt




def call_llm(prompt):

    response = client.messages.create(
        model = 'claude-haiku-4-5-20251001',
        max_tokens = 1000,
        tools=[{"type": "web_search_20250305", "name": "web_search"}],
        messages = [
            {'role' : 'user', 'content' : prompt}
        ]
    )

    return response.content[0].text


if __name__ == "__main__":

    ideologies = ['Objectivism', "Socialism", 'Nihilism', 'Communism', 'Advaita vedantha']
    topic = 'Reason is means for going forward'

    debate_history = []

    for i in range(len(ideologies)):

        if i == 0:
            point = build_debate_prompt(ideologies[i], topic)
        else:
            point = build_response_prompt(ideologies[i], topic, debate_history)

        argument = call_llm(point) 
        print(argument)
        print("---------")

        debate_history.append({
            "ideology" : ideologies[i],
            "text" : argument
        })
