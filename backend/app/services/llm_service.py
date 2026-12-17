from groq import AsyncGroq

from app.core.config import GROQ_API_KEY, GROQ_MODEL

#Initialize the Groq Client
client = (
    AsyncGroq(api_key=GROQ_API_KEY)
    if GROQ_API_KEY
    else None
)

async def generate_response(message: str) -> str:

    if client is None: 
        raise RuntimeError(
            "GROQ_API_KEY  is missing check you .env file."
        )

    completion = await client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {
            "role": "system",
            "content": "You are a helpful AI research assistant."
                       "Explain technical concepts clearly"
                       "with practical example."
            },
            {
                "role": "user",
                "content": message
            }
        ],
        temperature=0.7,
        max_completion_tokens=1024
        
    )

    return   completion.choices[0].message.content or ""