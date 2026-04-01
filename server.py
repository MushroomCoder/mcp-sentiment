"""
MCP Server for Sentiment Analysis

This server exposes a single tool: analyze_sentiment
which uses TextBlob to analyze the sentiment of text.
"""

import json
import asyncio
from textblob import TextBlob
from mcp.server import FastMCP


# Initialize the MCP Server using FastMCP
mcp = FastMCP("sentiment-analyzer")


@mcp.tool()
async def analyze_sentiment(text: str) -> str:
    """
    Analyze the sentiment of given text using TextBlob.
    
    Args:
        text: The text to analyze for sentiment
    
    Returns:
        JSON string containing polarity, subjectivity, and assessment
    """
    if not text:
        raise ValueError("Text parameter is required")
    
    # Perform sentiment analysis using TextBlob
    blob = TextBlob(text)
    sentiment = blob.sentiment
    
    # Prepare result
    result = {
        "text": text,
        "polarity": round(sentiment.polarity, 2),      # -1 (negative) to 1 (positive)
        "subjectivity": round(sentiment.subjectivity, 2),  # 0 (objective) to 1 (subjective)
        "assessment": "positive" if sentiment.polarity > 0 else "negative" if sentiment.polarity < 0 else "neutral"
    }
    
    return json.dumps(result, indent=2)


if __name__ == "__main__":
    # Run the server on stdio
    asyncio.run(mcp.run_stdio_async())
