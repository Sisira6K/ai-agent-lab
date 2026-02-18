agent: agent
---
## Instructions – Python Best Practices
This document outlines best practices for writing Python code. this is intended for agent ai lab 

## Priority Order
1. Correctness
2. Readability & Maintainability
3. Security
4. Performance

## General Coding Standards
- Follow PEP 8 style guidelines
- Use meaningful variable and function names
- Prefer readability over cleverness
- Avoid deeply nested logic
- Use list/dict comprehensions where appropriate
- Limit line length to 79 characters
- Use consistent indentation (4 spaces)
- Avoid global variables
- Use virtual environments for dependencies
- Document code with comments where necessary
- Use version control (e.g., Git) effectively
- Write modular and reusable code

## Project Structure
- Keep business logic separate from I/O
- Use modules and packages appropriately
- Avoid circular imports
- Organize tests in a separate directory
- Use a consistent naming convention for files and directories

## Functions & Classes
- Write small, single-responsibility functions
- Use type hints for function signatures
- Add docstrings using Google or NumPy style
- Prefer dataclasses where applicable
- Use properties for computed attributes

## Error Handling
- Use specific exceptions
- Do not use bare `except`
- Fail fast with clear error messages
- Log errors instead of printing
- Clean up resources using context managers

## Logging
- Use the `logging` module
- Avoid `print()` for production code
- Include context in log messages
- Set appropriate log levels (DEBUG, INFO, WARNING, ERROR, CRITICAL)

## Performance & Memory
- Avoid unnecessary loops
- Prefer list/dict comprehensions where readable
- Use generators for large datasets
- Profile code to identify bottlenecks
- Cache results of expensive function calls when appropriate
- Avoid premature optimization
- Use built-in functions and libraries

## Security
- Do not hardcode secrets
- Use environment variables for configuration
- Validate external inputs
- Sanitize data before processing
- Keep dependencies up to date
- Avoid using eval() and exec()

## Testing
- Write pytest-compatible tests
- Prefer unit tests over integration tests
- Mock external services
- Achieve good test coverage

## Code Style Preferences
- Prefer f-strings over `.format()`
- Prefer pathlib over os.path
- Use `if __name__ == "__main__":` guards
- Use `with` statements for file operations

## Do / Don’t
- DO write explicit, readable code
- DO include edge case handling
- DO add docstrings for public functions
- DON’T use magic numbers
- DON’T suppress exceptions silently
- DON’T optimize prematurely


## AI-Specific Instructions
- When generating code, include type hints
- Explain complex logic with comments
- Suggest refactoring if code smells are detected
- Provide unit tests for generated functions
- Ensure generated code adheres to best practices outlined above
- When reviewing code, point out deviations from best practices
- Suggest improvements for readability, performance, and security
- When asked for optimization, balance performance with readability and maintainability




