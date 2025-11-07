from __future__ import annotations

import os
from typing import Final

from dotenv import load_dotenv
from langchain.chains import APIChain
from langchain.chains.api import open_meteo_docs
from langchain_community.chat_models import ChatOpenAI

load_dotenv()

OPENAI_MODEL: Final[str] = "gpt-3.5-turbo"


def _require_api_key() -> str:
    api_key = os.environ.get("OPENAI_API_KEY")
    if api_key is None:
        raise EnvironmentError("OPENAI_API_KEY is not set")
    return api_key


def main() -> None:
    llm = ChatOpenAI(api_key=_require_api_key(), model=OPENAI_MODEL)

    chain_new = APIChain.from_llm_and_api_docs(
        llm, open_meteo_docs.OPEN_METEO_DOCS, verbose=False
    )

    result = chain_new.run(
        "What is the weather like right now in Amsterdam, The Netherlands in degrees Celcius?"
    )
    print(result)


if __name__ == "__main__":
    main()
