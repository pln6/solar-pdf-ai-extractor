from openai import OpenAIError, RateLimitError, AuthenticationError, APIError, BadRequestError

# Mapping exceptions to messages
exceptions = {
    RateLimitError: "Quota exceeded.",
    AuthenticationError: "Invalid API key.",
    APIError: "Problem with OpenAI server.",
    OpenAIError: "OpenAI returned an error.",
    BadRequestError: "Invalid request.",
    TypeError: "Invalid data type.",
    ValueError: "Invalid data value.",
}