"""
Core Tool Architect pipeline: transforms user ideas into tool-augmented roadmaps.
"""
import json
import asyncio
from typing import List, Dict, Any
from models import (
    Tool, ToolAssignment, Task, Phase, ProjectProfile, Roadmap
)
from llm import LLM
from prompt_templates import get_template, fill_template


class ToolArchitect:
    """Main orchestrator for roadmap generation."""

    def __init__(self, llm: LLM):
        self.llm = llm

    def profile_project(self, user_idea: str) -> ProjectProfile:
        """
        Stage 1: Extract structured project profile from raw idea.
        """
        system = """You are a product strategist. Given a user's idea, extract a structured project profile.
Infer unstated but reasonable details based on context clues.
Output strict JSON matching this schema:
{
  "idea_summary": "...",
  "project_type": "...",
  "domain": "...",
  "primary_goal": "...",
  "target_user": "...",
  "constraints": ["..."],
  "channels": ["..."]
}

Be specific and avoid generic language."""

        user = f"""User idea:
{user_idea}

Extract the project profile as JSON."""

        result = self.llm.generate_json(system, user)

        return ProjectProfile(
            idea_summary=result["idea_summary"],
            project_type=result["project_type"],
            domain=result["domain"],
            primary_goal=result["primary_goal"],
            target_user=result["target_user"],
            constraints=result.get("constraints", []),
            channels=result.get("channels", [])
        )

    def plan_phases(self, project_profile: ProjectProfile) -> List[Dict[str, Any]]:
        """
        Stage 2: Generate concrete phases and tasks tailored to the project.
        Returns raw phase dicts (before tool routing).
        """
        system = """You are an AI product architect. Given a project profile, design 5–9 concrete phases
that would bring this idea to life end-to-end.

Rules:
- Each phase must have a specific, non-generic name and goal
- Reference the idea, domain, target user, and primary goal explicitly
- Each phase should have 3–6 tasks
- Each task must:
  - Have a clear description (what will be done)
  - Specify a concrete outcome (artifact, document, schema, etc.)
  - Optionally suggest required tool capabilities (e.g. ["ai_search", "copywriting"])

Avoid generic language like "Do research" or "Market analysis". Instead:
"Map competitive landscape for AI inbox assistants targeting solo founders"

Output JSON array of phases:
[
  {
    "name": "...",
    "goal": "...",
    "tasks": [
      {
        "description": "...",
        "outcome": "...",
        "suggested_capabilities": ["..."]
      }
    ]
  }
]"""

        profile_text = f"""Project Profile:
- Idea: {project_profile.idea_summary}
- Type: {project_profile.project_type}
- Domain: {project_profile.domain}
- Goal: {project_profile.primary_goal}
- Target User: {project_profile.target_user}
- Constraints: {', '.join(project_profile.constraints) if project_profile.constraints else 'None'}
- Channels: {', '.join(project_profile.channels) if project_profile.channels else 'Web'}

Generate the roadmap phases."""

        phases_raw = self.llm.generate_json(system, profile_text)
        return phases_raw if isinstance(phases_raw, list) else phases_raw.get("phases", [])

    def categorize_phase(self, phase_name: str, phase_goal: str) -> str:
        """
        Stage 3: Categorize phase type for UI tagging.
        Simple keyword-based heuristic (could be LLM-based for higher accuracy).
        """
        text = (phase_name + " " + phase_goal).lower()

        if any(kw in text for kw in ["research", "discover", "analyze", "competitive", "user interview"]):
            return "research"
        elif any(kw in text for kw in ["design", "brand", "visual", "copy", "content", "mockup"]):
            return "creative"
        elif any(kw in text for kw in ["build", "develop", "code", "implement", "integrate", "backend"]):
            return "build"
        elif any(kw in text for kw in ["launch", "deploy", "go-live", "ship", "release"]):
            return "launch"
        elif any(kw in text for kw in ["monitor", "ops", "maintain", "scale", "support"]):
            return "ops"
        else:
            return "build"  # default

    def route_task_to_tools(
        self,
        task: Dict[str, Any],
        tool_registry: List[Tool],
        project_profile: ProjectProfile
    ) -> List[Dict[str, Any]]:
        """
        Stage 4a: Route a task to 1–3 best-fit tools using keyword matching.
        Returns list of dicts with tool_slug, fit_reason, confidence.
        """
        # Combine task text for matching
        task_text = f"{task['description']} {task['outcome']}".lower()

        # Score each tool
        tool_scores = []
        for tool in tool_registry:
            score = 0
            matched_keywords = []

            # Check tool name
            if tool.name.lower() in task_text:
                score += 3
                matched_keywords.append(tool.name)

            # Check best_for descriptions
            for use_case in tool.best_for:
                use_case_lower = use_case.lower()
                # Split into keywords and check for matches
                keywords = use_case_lower.split()
                for keyword in keywords:
                    if len(keyword) > 3 and keyword in task_text:  # Skip short words
                        score += 1
                        if keyword not in matched_keywords:
                            matched_keywords.append(keyword)

            # Check categories
            for category in tool.categories:
                if category.lower() in task_text:
                    score += 2
                    if category not in matched_keywords:
                        matched_keywords.append(category)

            if score > 0:
                # Normalize confidence (cap at 1.0)
                confidence = min(score / 10.0, 1.0)

                # Generate fit reason based on matched keywords
                if matched_keywords:
                    fit_reason = f"Matches task keywords: {', '.join(matched_keywords[:3])}"
                else:
                    fit_reason = f"Relevant for {tool.categories[0]} tasks"

                tool_scores.append({
                    "tool_slug": tool.slug,
                    "fit_reason": fit_reason,
                    "confidence": confidence,
                    "score": score
                })

        # Sort by score and return top 3
        tool_scores.sort(key=lambda x: x["score"], reverse=True)
        results = tool_scores[:3]

        # Remove the internal score field
        for result in results:
            del result["score"]

        return results

    def generate_best_prompt(
        self,
        task: Dict[str, Any],
        tool: Tool,
        project_profile: ProjectProfile,
        phase_type: str
    ) -> str:
        """
        Stage 4b: Generate a tool-specific, copy-pastable prompt for the task.
        Uses templates for common tools, LLM generation for niche tools.
        """
        # Try to get template
        template = get_template(tool.slug, phase_type)

        if template:
            # Use template (instant)
            return fill_template(template, task, project_profile, phase_type)
        else:
            # Fall back to LLM generation for tools without templates
            system = f"""You are an expert user of the tool **{tool.name}**.

Your job is to write the single best prompt that a human can paste into {tool.name} to complete the task described below.

Requirements:
- Reference the project's idea, domain, and target user for context
- Describe the task clearly
- Specify the desired output format very clearly (e.g. table, bullet list, JSON, storyboard, etc.)
- Include any relevant constraints from the project profile
- Be concise but highly specific — NOT generic
- Output ONLY the prompt text (no preamble, no meta-commentary)

Tool context:
- Categories: {', '.join(tool.categories)}
- Best for: {', '.join(tool.best_for)}
"""

            user = f"""Project Profile:
- Idea: {project_profile.idea_summary}
- Domain: {project_profile.domain}
- Target User: {project_profile.target_user}
- Primary Goal: {project_profile.primary_goal}
- Constraints: {', '.join(project_profile.constraints) if project_profile.constraints else 'None'}

Task:
- Description: {task['description']}
- Desired Outcome: {task['outcome']}

Generate the best prompt for {tool.name}."""

            # Use Haiku for prompt generation (10x cheaper, 2-3x faster than Sonnet)
            return self.llm.generate(system, user, response_format="text", model=self.llm.haiku_model, max_tokens=1024)

    async def generate_best_prompt_async(
        self,
        task: Dict[str, Any],
        tool: Tool,
        project_profile: ProjectProfile,
        phase_type: str
    ) -> str:
        """
        Async version of generate_best_prompt for parallel execution.
        """
        # Try to get template
        template = get_template(tool.slug, phase_type)

        if template:
            # Use template (instant)
            return fill_template(template, task, project_profile, phase_type)
        else:
            # Fall back to LLM generation for tools without templates
            system = f"""You are an expert user of the tool **{tool.name}**.

Your job is to write the single best prompt that a human can paste into {tool.name} to complete the task described below.

Requirements:
- Reference the project's idea, domain, and target user for context
- Describe the task clearly
- Specify the desired output format very clearly (e.g. table, bullet list, JSON, storyboard, etc.)
- Include any relevant constraints from the project profile
- Be concise but highly specific — NOT generic
- Output ONLY the prompt text (no preamble, no meta-commentary)

Tool context:
- Categories: {', '.join(tool.categories)}
- Best for: {', '.join(tool.best_for)}
"""

            user = f"""Project Profile:
- Idea: {project_profile.idea_summary}
- Domain: {project_profile.domain}
- Target User: {project_profile.target_user}
- Primary Goal: {project_profile.primary_goal}
- Constraints: {', '.join(project_profile.constraints) if project_profile.constraints else 'None'}

Task:
- Description: {task['description']}
- Desired Outcome: {task['outcome']}

Generate the best prompt for {tool.name}."""

            # Use Haiku for prompt generation (10x cheaper, 2-3x faster than Sonnet)
            return await self.llm.generate_async(system, user, response_format="text", model=self.llm.haiku_model, max_tokens=1024)

    async def generate_prompts_for_task(
        self,
        task_raw: Dict[str, Any],
        tool_matches: List[Dict[str, Any]],
        tool_registry: List[Tool],
        profile: ProjectProfile,
        phase_type: str
    ) -> List[ToolAssignment]:
        """
        Generate prompts for all tools in parallel for a single task.
        Returns list of ToolAssignments.
        """
        async_tasks = []
        tool_data = []

        for match in tool_matches[:3]:  # max 3 tools per task
            tool_obj = next((t for t in tool_registry if t.slug == match["tool_slug"]), None)
            if not tool_obj:
                continue

            tool_data.append((tool_obj, match))
            async_tasks.append(
                self.generate_best_prompt_async(task_raw, tool_obj, profile, phase_type)
            )

        # Execute all prompt generations in parallel
        prompts = await asyncio.gather(*async_tasks)

        # Build tool assignments
        tool_assignments = []
        for (tool_obj, match), best_prompt in zip(tool_data, prompts):
            tool_assignments.append(ToolAssignment(
                tool_slug=match["tool_slug"],
                fit_reason=match["fit_reason"],
                confidence=match["confidence"],
                best_prompt=best_prompt
            ))

        return tool_assignments

    def generate_roadmap(
        self,
        user_idea: str,
        tool_registry: List[Tool],
        progress_callback=None
    ) -> Roadmap:
        """
        End-to-end pipeline: idea → roadmap with tool assignments and prompts.

        Args:
            user_idea: The user's project idea
            tool_registry: List of available tools
            progress_callback: Optional function(stage, message, percent) to report progress
        """
        def report_progress(stage: str, message: str, percent: int):
            """Helper to report progress via callback and print."""
            print(f"{message}")
            if progress_callback:
                progress_callback(stage, message, percent)

        # Stage 1: Profile
        report_progress("profiling", "🔍 Profiling project...", 5)
        profile = self.profile_project(user_idea)
        report_progress("profiling", f"   → Type: {profile.project_type}", 10)
        report_progress("profiling", f"   → Domain: {profile.domain}", 12)
        report_progress("profiling", f"   → User: {profile.target_user}", 15)

        # Stage 2: Plan phases
        report_progress("planning", "\n📋 Planning phases...", 20)
        phases_raw = self.plan_phases(profile)
        report_progress("planning", f"   → Generated {len(phases_raw)} phases", 30)

        # Stage 3 & 4: Categorize, route tools, generate prompts
        report_progress("routing", "\n🛠️  Routing tools and generating prompts...", 35)
        phases = []
        template_count = 0
        llm_count = 0

        total_phases = len(phases_raw)
        for i, phase_raw in enumerate(phases_raw):
            phase_type = self.categorize_phase(phase_raw["name"], phase_raw["goal"])
            # Progress from 35% to 95% across all phases
            phase_progress = 35 + int((i / total_phases) * 60)
            report_progress("routing", f"   → Phase {i+1}/{len(phases_raw)}: {phase_raw['name']}", phase_progress)

            tasks = []

            # Collect all tasks for parallel processing
            task_data = []
            for j, task_raw in enumerate(phase_raw["tasks"]):
                # Route tools
                tool_matches = self.route_task_to_tools(task_raw, tool_registry, profile)
                task_data.append((j, task_raw, tool_matches))

            # Generate prompts for all tasks in parallel
            async def process_tasks():
                async_tasks = []
                for j, task_raw, tool_matches in task_data:
                    async_tasks.append(
                        self.generate_prompts_for_task(task_raw, tool_matches, tool_registry, profile, phase_type)
                    )
                return await asyncio.gather(*async_tasks)

            # Run async tasks
            all_tool_assignments = asyncio.run(process_tasks())

            # Build tasks with results
            for (j, task_raw, tool_matches), tool_assignments in zip(task_data, all_tool_assignments):
                # Count templates vs LLM usage
                for assignment in tool_assignments:
                    tool_obj = next((t for t in tool_registry if t.slug == assignment.tool_slug), None)
                    if tool_obj:
                        template = get_template(tool_obj.slug, phase_type)
                        if template:
                            print(f"      • Task {j+1}: Using template for {tool_obj.name}")
                            template_count += 1
                        else:
                            print(f"      • Task {j+1}: Generating prompt for {tool_obj.name} (LLM)")
                            llm_count += 1

                tasks.append(Task(
                    id=f"P{i+1}T{j+1}",
                    description=task_raw["description"],
                    outcome=task_raw["outcome"],
                    tools=tool_assignments
                ))

            phases.append(Phase(
                id=f"P{i+1}",
                name=phase_raw["name"],
                goal=phase_raw["goal"],
                phase_type=phase_type,
                tasks=tasks
            ))

        report_progress("complete", f"\n✅ Roadmap generation complete!", 100)
        report_progress("complete", f"   → {template_count} prompts from templates (instant)", 100)
        report_progress("complete", f"   → {llm_count} prompts from LLM", 100)
        report_progress("complete", f"   → Total LLM calls: {2 + llm_count} (2 planning + {llm_count} prompts)", 100)
        return Roadmap(project_profile=profile, phases=phases)

    def roadmap_to_json(self, roadmap: Roadmap) -> Dict[str, Any]:
        """Convert Roadmap dataclass to JSON-serializable dict."""
        return {
            "project_profile": {
                "idea_summary": roadmap.project_profile.idea_summary,
                "project_type": roadmap.project_profile.project_type,
                "domain": roadmap.project_profile.domain,
                "primary_goal": roadmap.project_profile.primary_goal,
                "target_user": roadmap.project_profile.target_user,
                "constraints": roadmap.project_profile.constraints,
                "channels": roadmap.project_profile.channels
            },
            "phases": [
                {
                    "id": phase.id,
                    "name": phase.name,
                    "goal": phase.goal,
                    "phase_type": phase.phase_type,
                    "tasks": [
                        {
                            "id": task.id,
                            "description": task.description,
                            "outcome": task.outcome,
                            "tools": [
                                {
                                    "tool_slug": tool.tool_slug,
                                    "fit_reason": tool.fit_reason,
                                    "confidence": tool.confidence,
                                    "best_prompt": tool.best_prompt
                                }
                                for tool in task.tools
                            ]
                        }
                        for task in phase.tasks
                    ]
                }
                for phase in roadmap.phases
            ]
        }
