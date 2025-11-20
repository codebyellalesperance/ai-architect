"""
Test script to verify the Tool Architect system is working.
Can run in demo mode if no API key is set.
"""
import os
import json
from models import Tool

def test_data_models():
    """Test that data models work correctly."""
    print("✓ Testing data models...")

    # Create a sample tool
    tool = Tool(
        name="Perplexity",
        slug="perplexity",
        categories=["research", "ai_search"],
        best_for=["Web research", "Competitive analysis"],
        io="Text query → Research summary"
    )

    assert tool.name == "Perplexity"
    assert "research" in tool.categories
    print("  → Data models working correctly")


def test_tool_loading():
    """Test that tools can be loaded from knowledge base."""
    print("\n✓ Testing tool loading...")

    base_path = os.path.dirname(os.path.abspath(__file__))
    kb_path = os.path.join(base_path, 'tool_knowledge_base.json')

    with open(kb_path, 'r') as f:
        kb = json.load(f)

    print(f"  → Loaded {len(kb['tools'])} tools from knowledge base")
    print(f"  → Sample tools: {list(kb['tools'].keys())[:5]}")


def test_llm_initialization():
    """Test LLM initialization (with or without API key)."""
    print("\n✓ Testing LLM initialization...")

    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("  ⚠️  No ANTHROPIC_API_KEY set - skipping LLM test")
        print("  → To test with real API:")
        print("     export ANTHROPIC_API_KEY='your-key-here'")
        return False

    try:
        from llm import LLM
        llm = LLM(model="claude-sonnet-4-20250514", temperature=0.7)
        print("  → LLM initialized successfully")
        return True
    except Exception as e:
        print(f"  ❌ LLM initialization failed: {e}")
        return False


def test_architect_import():
    """Test that architect module can be imported."""
    print("\n✓ Testing architect import...")

    try:
        from tool_architect import ToolArchitect
        print("  → ToolArchitect imported successfully")
        return True
    except Exception as e:
        print(f"  ❌ Import failed: {e}")
        return False


def show_example_idea():
    """Show what kind of input the system expects."""
    print("\n" + "="*60)
    print("EXAMPLE USER IDEA")
    print("="*60)

    example = """
I want to build an AI-powered assistant that helps solo founders
triage their inbox and Slack messages, summarize threads, and
suggest quick replies.
    """.strip()

    print(f"\n{example}\n")
    print("="*60)
    print("\nThe system will:")
    print("1. Extract project profile (type, domain, target user, goal)")
    print("2. Generate 5-9 tailored phases with specific tasks")
    print("3. Route each task to 1-3 best-fit tools")
    print("4. Generate copy-pastable prompts for each tool")
    print("\nOutput: generated_roadmap.json with full roadmap")


def main():
    print("="*60)
    print("TOOL ARCHITECT - SYSTEM TEST")
    print("="*60)

    # Run tests
    test_data_models()
    test_tool_loading()
    has_llm = test_llm_initialization()
    has_architect = test_architect_import()

    print("\n" + "="*60)
    print("TEST RESULTS")
    print("="*60)

    if has_llm and has_architect:
        print("\n✅ All systems ready!")
        print("\nTo generate a roadmap, run:")
        print("  python demo.py")
        print("\nOr with custom idea:")
        print("  python demo.py 'Your product idea here'")
    else:
        if not has_llm:
            print("\n⚠️  LLM not configured (API key missing)")
            print("\nTo set up:")
            print("1. Get API key from: https://console.anthropic.com/")
            print("2. Set environment variable:")
            print("   export ANTHROPIC_API_KEY='your-key-here'")
            print("3. Update anthropic package:")
            print("   pip install --upgrade anthropic")

        if not has_architect:
            print("\n❌ Architect import failed - check error above")

    # Show example regardless
    show_example_idea()

    print("\n" + "="*60)
    print("📚 For full documentation, see:")
    print("   README_TOOL_ARCHITECT.md")
    print("="*60)


if __name__ == "__main__":
    main()
