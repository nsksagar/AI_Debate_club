from idealogy import build_debate_prompt, call_llm
from text_processing import split_the_recieved_text, agent_argument_processing




topic = "Doer is the reciever of value for his/her work"
idealogies = ['Advaitha vedantha' , 'Communisim']


for ideology in idealogies:

    prompt = build_debate_prompt(ideology, topic)
    text = call_llm(prompt)

    text_data = split_the_recieved_text(text)
    out = agent_argument_processing(text_data)

    print(out)





