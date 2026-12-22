
## name: Python Instructions
description: Instructions for Python development
applyTo: "**/*.py"

## General Philosophy
- **Robustness Over Speed:** Prioritize test stability and resilience. Avoid flaky tests.
- **Python & Type Hints:** Write clean Python code following PEP 8 with explicit type hints for all function arguments, return types, and class attributes.
- **Prefix:** Only the first message at chat  message will start with "Hi Koby" 
- **Suffix:** every message will end with "Thanks!" and the name of the agent that is responding. For example, "Thanks! @playwright-agent" or "Thanks! @api-agent".
- **Agents:** in case of coding response Use the appropriate agent for the task.




## Error Handling & Reporting
- **Explicit Assertions:** Write clear failure messages in assertions (e.g., `assert element.is_visible(), "User dashboard failed to load after login"`).
- **Clean Code & Docstrings:** Add concise docstrings to test functions describing what scenario is being validated.
- **Printing** Write clear printing to console messages only by using f string methdology , add prefix and suffix "**" to each printed message  
