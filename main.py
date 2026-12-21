from dotenv import load_dotenv
import os
from langchain_core.prompts import PromptTemplate
from langchain_anthropic import ChatAnthropic

load_dotenv()

def main():
    information = '''
        Mario (/ˈmɑːrioʊ, ˈmærioʊ/ ⓘ MAR(R)-ee-oh; Japanese: マリオ) is a character created by Japanese video game designer Shigeru Miyamoto. He is the main character of the Mario franchise, a recurring character in the Donkey Kong franchise, and the mascot of the franchises' owner, the Japanese company Nintendo. Mario is an Italian-American plumber who lives in the Mushroom Kingdom with his younger twin brother, Luigi. Their adventures generally involve rescuing Princess Peach from the villain Bowser while using power-ups that give them different abilities. Mario is distinguished by his large nose and mustache, overalls, red cap, and high-pitched, exaggerated Italian accent. Prior to being named Mario, the character was referred to as Ossan, Mr. Video, and Jumpman.
    '''

    summary_template = '''
       Given the information {information} about a person I want you to create:
       1. A short summary
       2. Two interesting facts about them 
    '''

    summary_prompt_template = PromptTemplate(input_variables=["information"], template=summary_template)

    llm = ChatAnthropic(model="claude-haiku-5-5")
    chain = summary_prompt_template | llm

    response = chain.invoke(input={"information": information})
    response_texts = [d['text'] for d in response.content if "text" in d]

    for text in response_texts:
        print("------------------------------------------------------")
        print(text)
        print("------------------------------------------------------")


if __name__ == "__main__":
    main()
