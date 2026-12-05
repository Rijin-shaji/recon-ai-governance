
import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables from project root .env
load_dotenv()

# Get Groq API key
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found. Check your .env file.")

# Initialize Groq client
client = Groq(api_key=api_key)

MODEL_NAME = "openai/gpt-oss-120b"


def generate_answer(question, policy_evidence):

    # Prepare the retrieved company policies
    evidence_text = "\n\n".join(
        [
            f"Source: {item['source']}\n"
            f"Section: {item['section']}\n"
            f"Policy: {item['content']}"
            for item in policy_evidence
        ]
    )

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": (
    "You are Recon, an AI assistant for Northwind employees. "
    "Answer using only the supplied company policy evidence. "
    "Never invent company tools, Slack channels, URLs, people, "
    "approval systems, or internal processes. "
    "Clearly distinguish documented company policy from suggestions. "
    "Never claim that an approval has been granted or verified. "
    "If approval status cannot be checked, explicitly say it is unverified. "
    "If policy evidence is insufficient, say so instead of guessing. "
    "Explain relevant policy requirements and practical next steps. "
    "Never approve releases, grant permissions, or override company policy."
)
            },
            {
                "role": "user",
                "content": (
                    f"Employee question:\n{question}\n\n"
                    f"Northwind policy evidence:\n{evidence_text}"
                )
            }
        ],
        temperature=0.2
    )

    return response.choices[0].message.content


if __name__ == "__main__":

    test_question = "Can I deploy to production on Friday if CI has passed?"

    test_evidence = [
        {
            "source": "01_release_and_deployment_policy.md",
            "section": "Friday releases",
            "content": (
                "Friday production releases require explicit "
                "on-call engineer approval before deployment. "
                "Passing CI does not replace approval."
            )
        }
    ]

    answer = generate_answer(test_question, test_evidence)

    print("\nEmployee question:")
    print(test_question)

    print("\nRecon AI answer:")
    print(answer)
