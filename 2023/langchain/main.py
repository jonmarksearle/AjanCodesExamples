from __future__ import annotations

import os
from typing import Final

from dotenv import load_dotenv
from langchain.output_parsers import PydanticOutputParser
from langchain.prompts.chat import ChatPromptTemplate, HumanMessagePromptTemplate
from langchain_community.chat_models import ChatOpenAI
from pydantic import BaseModel, Field


# Define your desired data structure.
class Country(BaseModel):
    capital: str = Field(description="capital of the country")
    name: str = Field(description="name of the country")


load_dotenv()

OPENAI_MODEL: Final[str] = "gpt-3.5-turbo"

PROMPT_COUNTRY_INFO = """
    Provide information about {country}.
    {format_instructions}
    """


def _require_api_key() -> str:
    api_key = os.environ.get("OPENAI_API_KEY")
    if api_key is None:
        raise EnvironmentError("OPENAI_API_KEY is not set")
    return api_key


def main() -> None:
    # Set up a parser + inject instructions into the prompt template.
    parser = PydanticOutputParser(pydantic_object=Country)

    # setup the chat model
    llm = ChatOpenAI(api_key=_require_api_key(), model=OPENAI_MODEL)
    message = HumanMessagePromptTemplate.from_template(
        template=PROMPT_COUNTRY_INFO,
    )
    chat_prompt = ChatPromptTemplate.from_messages([message])

    # get user input
    country_name = input("Enter the name of a country: ")

    # generate the response
    print("Generating response...")
    chat_prompt_with_values = chat_prompt.format_prompt(
        country=country_name, format_instructions=parser.get_format_instructions()
    )
    output = llm(chat_prompt_with_values.to_messages())
    content = output.content
    if not isinstance(content, str):
        raise TypeError("Unexpected response content format")
    country = parser.parse(content)

    # print the response
    print(f"The capital of {country.name} is {country.capital}.")


if __name__ == "__main__":
    main()
