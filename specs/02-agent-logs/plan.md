# Plan
Status: Checked

Use create_agent with a MemorySaver and closure-bound tools. Middleware order: input guardrail, PII transformations, model limit, tool limit, human approval, logging/error middleware, leak check. Log input/output at the chat entrypoint and tool calls around execution. Verify limits and approval on fake models. CLI resumes the interrupted thread after staff decisions.
