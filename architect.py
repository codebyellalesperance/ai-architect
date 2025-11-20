import json
import sys
import os

def load_knowledge_base():
    base_path = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(base_path, 'tool_knowledge_base.json'), 'r') as f:
        return json.load(f)

def categorize_phase(phase_name, tool_category, tool_best_for):
    """Intelligently categorize a phase based on its content and tool"""
    phase_lower = phase_name.lower()
    category_lower = tool_category.lower()
    best_for_text = ' '.join(tool_best_for).lower()

    # Research keywords
    research_keywords = ['research', 'market', 'analysis', 'competitor', 'audience', 'trend', 'insight', 'data', 'analytics']
    # Creative keywords
    creative_keywords = ['design', 'visual', 'brand', 'logo', 'creative', 'image', 'video', 'content', 'copy', 'writing', 'music', 'audio']
    # Build keywords
    build_keywords = ['build', 'develop', 'code', 'website', 'app', 'prototype', 'implementation', 'technical', 'infrastructure']
    # Launch keywords
    launch_keywords = ['launch', 'deploy', 'marketing', 'promotion', 'social', 'distribution', 'campaign', 'release', 'publish']

    combined_text = f"{phase_lower} {category_lower} {best_for_text}"

    # Count keyword matches
    research_score = sum(1 for kw in research_keywords if kw in combined_text)
    creative_score = sum(1 for kw in creative_keywords if kw in combined_text)
    build_score = sum(1 for kw in build_keywords if kw in combined_text)
    launch_score = sum(1 for kw in launch_keywords if kw in combined_text)

    # Return category with highest score
    scores = {
        'research': research_score,
        'creative': creative_score,
        'build': build_score,
        'launch': launch_score
    }

    # Get the category with max score, fallback to research if all zeros
    max_category = max(scores, key=scores.get)
    return max_category if scores[max_category] > 0 else 'research'

def generate_blueprint(idea, knowledge_base):
    tools = knowledge_base['tools']

    # Simple keyword matching to pick the right blueprint
    # In V2, this would be an LLM classifier
    if "video" in idea.lower() or "content" in idea.lower() or "tiktok" in idea.lower():
        blueprint_key = "content_creation"
    else:
        blueprint_key = "brand_launch"

    blueprint_steps = knowledge_base['blueprints'][blueprint_key]['steps']

    output = {
        "title": f"AI Architect Blueprint: {idea}",
        "goal": f"Transform '{idea}' into a fully functioning {blueprint_key.replace('_', ' ')}.",
        "phases": []
    }

    for i, step in enumerate(blueprint_steps, 1):
        tool_id = step['tool_id']
        tool = tools[tool_id]
        phase_name = step['phase']

        # Determine category based on tool category and phase name
        category = categorize_phase(phase_name, tool['category'], tool['best_for'])

        # Simple template filling
        prompt = tool['prompt_template'].replace("{{concept}}", idea)
        prompt = prompt.replace("{{brand_description}}", idea)
        prompt = prompt.replace("{{role}}", "World-Class Brand Strategist")
        prompt = prompt.replace("{{style}}", "modern, premium, minimalist")
        prompt = prompt.replace("{{lighting}}", "studio lighting")
        prompt = prompt.replace("{{aspect_ratio}}", "16:9")
        prompt = prompt.replace("{{framework}}", "Next.js 14")
        prompt = prompt.replace("{{css_library}}", "Tailwind CSS")
        prompt = prompt.replace("{{core_feature}}", "landing page")
        prompt = prompt.replace("{{config_file}}", "package.json")
        prompt = prompt.replace("{{content_type}}", "website copy")
        prompt = prompt.replace("{{tone}}", "professional yet engaging")
        prompt = prompt.replace("{{avoid_list}}", "generic buzzwords, 'unleash', 'elevate'")

        phase_data = {
            "number": i,
            "name": phase_name,
            "tool": tool['name'],
            "best_for": tool['best_for'],
            "prompt": prompt,
            "pitfalls": tool['pitfalls'],
            "instruction": step['instruction'],
            "category": category
        }
        output["phases"].append(phase_data)

    return output

def print_blueprint(data):
    print(f"# 🏗️ {data['title']}\n")
    print(f"> **Goal:** {data['goal']}\n")
    print("---\n")

    for phase in data['phases']:
        print(f"## Phase {phase['number']}: {phase['name']}")
        print(f"**🛠️ Tool:** `{phase['tool']}`")
        print(f"**🎯 Best For:** {', '.join(phase['best_for'])}")

        print(f"\n### 📝 The Prompt")
        print("```text")
        print(phase['prompt'])
        print("```")

        print(f"\n### ⚠️ Watch Out (Pitfalls)")
        for pitfall in phase['pitfalls']:
            print(f"- 🛑 {pitfall}")

        print(f"\n### 💡 Instruction")
        print(f"{phase['instruction']}")
        print("\n---\n")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python architect.py 'Your Idea Here'")
        sys.exit(1)

    user_idea = sys.argv[1]
    kb = load_knowledge_base()
    data = generate_blueprint(user_idea, kb)
    print_blueprint(data)
