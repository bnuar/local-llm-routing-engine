def route_prompt(prompt: str) -> str:
    """
    Simulated routing logic for LLM workflow.
    Future goal:
    - Pass structured tasks to reasoning model
    - Pass output to polish model
    """
    if "analyze" in prompt.lower():
        return "Routing to reasoning model..."
    else:
        return "Routing to polish model..."


def main():
    test_prompt = "Analyze this Shopify page for SEO."
    result = route_prompt(test_prompt)
    print(result)


if __name__ == "__main__":
    main()
