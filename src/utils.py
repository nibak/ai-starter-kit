def format_prompt(prompt_template, **kwargs):
    """
    Fill in the prompt template with keyword arguments.
    """
    return prompt_template.format(**kwargs)