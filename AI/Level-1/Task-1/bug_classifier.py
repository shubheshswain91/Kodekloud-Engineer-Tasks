import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),
    base_url=os.environ.get("OPENAI_API_BASE"),
)


def clarify_bug(description: str) -> str:
    prompt = (
        "Rewrite the following informal bug report into a clear, structured, "
        "and professional issue summary with sections for Summary, Steps to Reproduce, "
        f"Expected Behavior, and Actual Behavior:\n\n{description}"
    )

    completion = client.chat.completions.create(
        model="gpt-5.6-luna",
        messages=[
            {"role": "user", "content": prompt}
        ],
        max_tokens=1024,
        temperature=0.0,
    )

    return completion.choices[0].message.content

if __name__ == "__main__":
    bug_report = "App keeps crashing when I click save."
    response = clarify_bug(bug_report)
    print(response)
