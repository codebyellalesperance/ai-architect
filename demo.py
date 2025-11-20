"""
Demo script showing the Tool Architect in action.
Requires ANTHROPIC_API_KEY environment variable.
"""
import json
import os
import sys
from models import Tool
from tool_architect import ToolArchitect
from llm import LLM


def load_sample_tools() -> list[Tool]:
    """Load sample tools from the existing knowledge base."""
    base_path = os.path.dirname(os.path.abspath(__file__))
    kb_path = os.path.join(base_path, 'tool_knowledge_base.json')

    with open(kb_path, 'r') as f:
        kb = json.load(f)

    tools = []
    # Convert a subset of tools from the KB to Tool objects
    tool_selection = [
        "perplexity", "claude_sonnet", "chatgpt",
        "midjourney", "dalle3", "ideogram",
        "cursor", "windsurf", "copilot",
        "notion_ai", "gamma",
        "zapier", "make",
        "runway", "capcut"
    ]

    for slug in tool_selection:
        if slug in kb["tools"]:
            t = kb["tools"][slug]
            # Parse categories from the tool data
            categories = [t.get("category", "general")]

            tools.append(Tool(
                name=t["name"],
                slug=slug,
                categories=categories,
                best_for=t["best_for"],
                io=None
            ))

    return tools


def main():
    # Check for API key
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("❌ Error: ANTHROPIC_API_KEY environment variable not set.")
        print("\nTo use this demo:")
        print("1. Get your API key from https://console.anthropic.com/")
        print("2. Set it in your environment:")
        print("   export ANTHROPIC_API_KEY='your-key-here'")
        print("3. Run this script again")
        sys.exit(1)

    # Sample user idea (can be passed as CLI arg)
    if len(sys.argv) > 1:
        user_idea = " ".join(sys.argv[1:])
    else:
        user_idea = """
        I want to build an AI-powered assistant that helps solo founders triage their inbox
        and Slack messages, summarize threads, and suggest quick replies.
        """

    print("="*80)
    print("TOOL ARCHITECT - AI Roadmap Generator")
    print("="*80)
    print(f"\n💡 User Idea:\n{user_idea.strip()}\n")
    print("="*80 + "\n")

    # Load tool registry
    print("📚 Loading tool registry...")
    tool_registry = load_sample_tools()
    print(f"   → Loaded {len(tool_registry)} tools\n")

    # Initialize architect
    try:
        llm = LLM(model="claude-sonnet-4-20250514", temperature=0.7)
        architect = ToolArchitect(llm)
    except Exception as e:
        print(f"❌ Failed to initialize LLM: {e}")
        sys.exit(1)

    # Generate roadmap
    try:
        roadmap = architect.generate_roadmap(user_idea, tool_registry)
        roadmap_json = architect.roadmap_to_json(roadmap)

        # Save to file
        output_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "generated_roadmap.json"
        )
        with open(output_path, 'w') as f:
            json.dump(roadmap_json, f, indent=2)

        print(f"\n💾 Roadmap saved to: {output_path}")

        # Print summary
        print("\n" + "="*80)
        print("ROADMAP SUMMARY")
        print("="*80)
        print(f"\n📊 Project: {roadmap.project_profile.idea_summary}")
        print(f"🎯 Goal: {roadmap.project_profile.primary_goal}")
        print(f"👤 Target User: {roadmap.project_profile.target_user}")
        print(f"\n📋 {len(roadmap.phases)} Phases Generated:")

        for phase in roadmap.phases:
            print(f"\n  {phase.id}: {phase.name} [{phase.phase_type}]")
            print(f"     Goal: {phase.goal}")
            print(f"     Tasks: {len(phase.tasks)}")

            for task in phase.tasks:
                print(f"        • {task.description}")
                for tool_assignment in task.tools:
                    print(f"          → {tool_assignment.tool_slug} (confidence: {tool_assignment.confidence:.2f})")

        print("\n" + "="*80)
        print("\n📖 To view full roadmap with prompts:")
        print(f"   cat {output_path}")
        print("\n💡 Example of a generated prompt:")
        if roadmap.phases and roadmap.phases[0].tasks and roadmap.phases[0].tasks[0].tools:
            first_prompt = roadmap.phases[0].tasks[0].tools[0]
            print(f"\n   Task: {roadmap.phases[0].tasks[0].description}")
            print(f"   Tool: {first_prompt.tool_slug}")
            print(f"   Prompt:\n")
            print("   " + "\n   ".join(first_prompt.best_prompt.split("\n")[:10]))
            if len(first_prompt.best_prompt.split("\n")) > 10:
                print("   ...")

        print("\n" + "="*80)

    except Exception as e:
        print(f"\n❌ Error generating roadmap: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
