#!/usr/bin/env python
import sys
import warnings
from datetime import datetime
from debate.crew import Debate

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


def run():
    """
    Run the crew.
    """
    inputs = {
        'motion': 'There needs to be strict laws to regulate LLMs',
    }

    try:
        result = Debate().crew().kickoff(inputs=inputs)
        # result.raw (or result) depends on your Crew API - adjust if needed
        print("=== Raw result ===")
        print(result.raw if hasattr(result, "raw") else result)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


if __name__ == "__main__":
    run()
