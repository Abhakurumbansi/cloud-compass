# CloudCompass – Kiro Prompts

## Prompt 1: Problem Understanding
You are designing a decision-support tool called CloudCompass. The purpose of this tool is to help users choose between AWS, Azure, and GCP.

Many users struggle to select a cloud provider because most resources only describe features and services, not how to make an actual decision.

Understand the problem from a beginner’s perspective. Identify why choosing a cloud platform is confusing for students, beginners, and early-stage startups.

The tool should consider user constraints such as budget, experience level, region, and project type.

Do not provide a single “best cloud” answer. The goal is to help users make an informed choice by comparing options logically and fairly.


## Prompt 2: Decision Logic
Design a rule-based decision engine to evaluate AWS, Azure, and GCP.

The decision engine should accept user inputs such as:
- Budget (low, medium, high)
- Experience level (beginner, intermediate, expert)
- Project type (student, startup, enterprise, AI or ML)
- Region preference (India or global)

Based on these inputs, assign relative scores to AWS, Azure, and GCP. Identify clear strengths (pros) and weaknesses (cons) for each cloud provider.

The decision logic must be transparent and explainable so users understand why one cloud provider is more suitable than others in a given scenario. Avoid bias toward any single platform.


## Prompt 3: Trade-off Explanation
Explain the trade-offs involved when choosing between AWS, Azure, and GCP.

For each cloud provider, describe:
- What it is best suited for
- What limitations or compromises the user accepts by choosing it

Focus on cost versus flexibility, learning curve versus power, vendor lock-in risks, and suitability for students, startups, and enterprise-level projects.

Use simple and beginner-friendly language. Make it clear that no cloud platform is perfect and every choice involves trade-offs.


## Prompt 4: Output Format
Generate a clear and structured output for the CloudCompass tool.

The output should include a comparison table showing AWS, Azure, and GCP side by side, highlighting best use cases, strengths, and limitations.

Provide a final recommendation based on the user’s constraints. Clearly explain why one option fits the user’s situation better than the others and explicitly mention the trade-offs involved.