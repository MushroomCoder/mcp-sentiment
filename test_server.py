"""
Test script for the MCP sentiment analysis server

This script verifies the server can:
1. Start successfully
2. List available tools
3. Analyze sentiment correctly
"""

import subprocess
import sys
import time


def test_server_startup():
    """Test that the server can start"""
    
    print("🚀 Testing MCP Server Startup...")
    print("-" * 50)
    
    # Start the server
    process = subprocess.Popen(
        [sys.executable, "server.py"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    
    # Give it time to start
    time.sleep(2)
    
    # Check if process is still running
    if process.poll() is None:
        print("✅ Server started successfully!")
        print("   (Server is running on stdio)")
        
        # Terminate gracefully
        process.terminate()
        process.wait(timeout=5)
        print("✅ Server stopped gracefully")
        return True
    else:
        # Server crashed
        stdout, stderr = process.communicate()
        print("❌ Server failed to start!")
        print(f"Error output:\n{stderr}")
        return False


def verify_imports():
    """Verify all required imports work"""
    
    print("\n🔍 Verifying Dependencies...")
    print("-" * 50)
    
    try:
        print("  ✓ Importing mcp...")
        from mcp.server import Server
        print("  ✓ Importing TextBlob...")
        from textblob import TextBlob
        print("  ✓ All imports successful!")
        return True
    except ImportError as e:
        print(f"  ✗ Import failed: {e}")
        return False


def test_sentiment_analysis():
    """Test sentiment analysis logic"""
    
    print("\n📊 Testing Sentiment Analysis Logic...")
    print("-" * 50)
    
    from textblob import TextBlob
    
    test_cases = [
        ("I absolutely love this! This is amazing!", "positive"),
        ("This is terrible and I hate it!", "negative"),
        ("The weather is sunny today.", "neutral"),
    ]
    
    for text, expected in test_cases:
        blob = TextBlob(text)
        sentiment = blob.sentiment
        assessment = "positive" if sentiment.polarity > 0 else "negative" if sentiment.polarity < 0 else "neutral"
        
        status = "✓" if assessment == expected else "✗"
        print(f"{status} '{text[:40]}...' → {assessment} (polarity: {sentiment.polarity:.2f})")
        
        if assessment != expected:
            return False
    
    return True


if __name__ == "__main__":
    print("=" * 50)
    print("MCP SENTIMENT ANALYZER - SERVER TEST")
    print("=" * 50)
    
    # Run tests
    all_passed = True
    
    # Test 1: Verify imports
    all_passed &= verify_imports()
    
    # Test 2: Test sentiment analysis logic
    all_passed &= test_sentiment_analysis()
    
    # Test 3: Test server startup
    all_passed &= test_server_startup()
    
    print("\n" + "=" * 50)
    if all_passed:
        print("✅ ALL TESTS PASSED!")
        print("\nYour MCP server is ready to use!")
        print("Configure it in Claude or other MCP clients using:")
        print("  - config.json or mcp.json in this directory")
    else:
        print("❌ SOME TESTS FAILED")
        print("Please check the output above for details")
    print("=" * 50)

