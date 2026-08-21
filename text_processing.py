import re

def split_the_recieved_text(text):
    text_data = []
    temp = []
    splitted_text = text.split('\n')

    for string in splitted_text:
        string = string.strip()  # treat whitespace-only lines as blank

        if string == '':
            if not temp:
                continue
            else:
                text_data.append(temp)
                temp = []
        else:
            temp.append(string)

    if temp:
        text_data.append(temp)

    return text_data


def agent_argument_processing(text_data):
    out = []

    for data in text_data:
        temp = {}
        for info in data:
            match = re.search(r"CLAIM\s+(\d+):\s*(.*)", info)
            match_2 = re.search(r"TYPE:\s*\[([^\]]+)\]", info)

            if match:
                temp["claim_number"] = int(match.group(1))
                temp["text"] = match.group(2)
            elif match_2:
                temp["tag"] = match_2.group(1)
            elif "explanation" not in temp:
                temp["explanation"] = info

        out.append(temp)

    return out




if __name__ == '__main__':


    text = """
    CLAIM 1: Forcing citizens to fund education through taxation violates individual property rights, as it requires people to surrender their earned income without consent.
    TYPE: [VALUE]
    Objectivism holds that individuals have absolute rights to the fruits of their labor, and coercive redistribution is inherently immoral regardless of the stated purpose.

    CLAIM 2: Free education programs create dependency on government, undermining individual initiative and self-reliance that are essential to human flourishing.
    TYPE: [VALUE]
    Objectivism values rational self-interest and personal responsibility as core to human dignity, and removing the direct cost-benefit relationship between effort and education erodes these virtues.

    CLAIM 3: Government monopolies on education reduce quality and innovation because they eliminate market competition and profit incentives that drive improvement.
    TYPE: [FACT]
    Evidence would show comparative outcomes between government-funded systems versus competitive private education markets in terms of innovation, efficiency metrics, and student achievement gains.

    CLAIM 4: Parents should bear the responsibility and cost of educating their children, as education is a personal benefit to the family, not a collective obligation.
    TYPE: [VALUE]
    Objectivism rejects the premise that society owes individuals benefits; rather, individuals pursuing their own rational interests create value through voluntary exchange.

    CLAIM 5: Voluntary charitable education and market-based solutions would more efficiently serve genuine educational needs without violating anyone's rights.
    TYPE: [FACT]
    Evidence would demonstrate that private institutions, scholarships, and mutual-aid societies historically provided education access while maintaining lower costs and higher accountability than government systems.
    """

    text_data = split_the_recieved_text(text)

    data = agent_argument_processing(text_data)

    print(data)