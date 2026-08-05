"""Use the CapSolver Agent tool set with a LangChain agent."""

import os

from capsolver_agent.langchain_tools import get_langchain_tools
from langchain.agents import create_agent


def main() -> None:
    agent = create_agent(
        model=f"openai:{os.getenv('OPENAI_MODEL', 'gpt-4.1-mini')}",
        tools=get_langchain_tools(),
        system_prompt=(
            "Use CapSolver only for lawful, user-authorized workflows. "
            "Never invent a page URL, CAPTCHA type, or site key."
        ),
    )
    result = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": os.getenv(
                        "DEMO_PROMPT",
                        "Check my CapSolver balance and explain the result.",
                    ),
                }
            ]
        }
    )
    print(result["messages"][-1].content)


if __name__ == "__main__":
    main()
