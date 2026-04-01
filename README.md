# MCP Sentiment Analyzer 🎯

A production-ready **Model Context Protocol (MCP) server** for sentiment analysis using TextBlob. Integrates seamlessly with Claude Desktop and other MCP clients.

## ✨ Features

- **Sentiment Analysis Tool** — Analyzes text sentiment with polarity, subjectivity, and assessment
- **MCP Protocol Compliant** — Works with Claude Desktop, VS Code, and any MCP-compatible client
- **FastMCP Implementation** — Simplified, modern server architecture
- **Stdio Transport** — No HTTP setup needed; runs locally
- **Production Ready** — Fully tested and error-handled

## 📦 Installation

### Prerequisites
- Python 3.10+
- pip

### Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/mcp-sentiment.git
   cd mcp-sentiment
   ```

2. **Create and activate virtual environment:**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # On Windows
   source .venv/bin/activate  # On macOS/Linux
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 Usage

### Option 1: With Claude Desktop

1. Add to Claude Desktop config (`~/.config/Claude/claude_desktop_config.json` on Mac/Linux or `%APPDATA%\Claude\claude_desktop_config.json` on Windows):
   ```json
   {
     "mcpServers": {
       "sentiment-analyzer": {
         "command": "python",
         "args": ["server.py"],
         "cwd": "/path/to/mcp-sentiment"
       }
     }
   }
   ```

2. Restart Claude Desktop

3. In Claude, ask:
   ```
   Use the analyze_sentiment tool to analyze: "I love this product!"
   ```

### Option 2: Direct CLI Testing

```bash
python server.py
```

The server will listen on stdin/stdout for MCP protocol messages.

## 🧪 Testing

Run the test suite:
```bash
python test_server.py
```

Expected output:
```
✓ 'I absolutely love this!' → positive (polarity: 0.69)
✓ 'This is terrible!' → negative (polarity: -1.00)
✓ 'The weather is sunny.' → neutral (polarity: 0.00)
✅ Server started successfully!
✅ ALL TESTS PASSED!
```

## 📊 Tool Details

### `analyze_sentiment`

**Input:**
```json
{
  "text": "string - text to analyze"
}
```

**Output:**
```json
{
  "text": "original text",
  "polarity": float (-1 to 1),
  "subjectivity": float (0 to 1),
  "assessment": "positive | negative | neutral"
}
```

**Metrics:**
- **Polarity:** -1 (most negative) to 1 (most positive)
- **Subjectivity:** 0 (objective) to 1 (subjective/opinion)
- **Assessment:** Human-readable label

## 🏗️ Project Structure

```
mcp-sentiment/
├── server.py           # Main MCP server implementation
├── app.py              # Original Gradio demo (deprecated)
├── config.json         # MCP client configuration
├── mcp.json            # Alternative MCP configuration
├── test_server.py      # Test suite
├── requirements.txt    # Python dependencies
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

## 🔧 Development

### Adding New Tools

Edit `server.py` and add a new tool:

```python
@mcp.tool()
async def my_new_tool(text: str) -> str:
    """Description of what this tool does"""
    # Implementation here
    return json.dumps({"result": "..."})
```

### Dependencies

- **mcp** (1.26.0+) — MCP SDK
- **textblob** (0.19.0+) — Sentiment analysis library
- **fastapi** — Web framework (included in mcp)

## 📋 Examples

### Positive Sentiment
```
Input: "I absolutely love this! This is amazing!"
Output:
  polarity: 0.89
  subjectivity: 0.87
  assessment: "positive"
```

### Negative Sentiment
```
Input: "This is terrible and I hate it!"
Output:
  polarity: -1.0
  subjectivity: 0.95
  assessment: "negative"
```

### Neutral Sentiment
```
Input: "The weather is cloudy today."
Output:
  polarity: 0.0
  subjectivity: 0.0
  assessment: "neutral"
```

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests

## 📜 License

MIT License - see LICENSE file for details

## 🙋 Support

For issues or questions:
1. Check existing GitHub issues
2. Create a new issue with detailed description
3. Include error messages and steps to reproduce

## 🎓 Learn More

- [MCP Documentation](https://modelcontextprotocol.io/)
- [TextBlob Documentation](https://textblob.readthedocs.io/)
- [Claude API Documentation](https://claude.ai/docs)

---

**Built with ❤️ using MCP and TextBlob**
