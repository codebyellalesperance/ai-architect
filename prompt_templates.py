"""
Prompt templates for common AI tools.
Each template is phase-specific with role-playing personas and best practices.
"""

# Template structure: tool_slug -> phase_type -> template string
# Available variables: {idea_summary}, {domain}, {target_user}, {primary_goal},
#                      {description}, {outcome}, {constraints}

PROMPT_TEMPLATES = {
    # AI Assistants
    "claude_sonnet": {
        "research": """You are a {domain} industry analyst with 10+ years of experience in market research and competitive analysis.

Research task: {description}
Project context: {idea_summary}
Target user: {target_user}
Primary goal: {primary_goal}

Required deliverable: {outcome}

Provide a comprehensive analysis with:
- Data-backed insights from recent industry trends
- Specific, actionable recommendations
- Citations and sources where applicable
- Clear structure with headers and bullet points""",

        "creative": """You are a seasoned copywriter and brand strategist with expertise in {domain}.

Creative task: {description}
Project: {idea_summary}
Target audience: {target_user}
Goal: {primary_goal}

Deliverable: {outcome}

Create compelling, audience-appropriate content that:
- Resonates with {target_user}
- Drives {primary_goal}
- Uses clear, engaging language
- Follows content best practices""",

        "build": """You are a senior software engineer with expertise in {domain} and full-stack development.

Development task: {description}
Project: {idea_summary} for {target_user}
Goal: {primary_goal}

Output required: {outcome}

Provide production-ready implementation with:
- Clean, maintainable code
- Proper error handling and edge cases
- Type safety and validation
- Inline comments for complex logic
- Performance considerations""",

        "launch": """You are a growth marketing strategist specializing in product launches in the {domain} space.

Launch task: {description}
Product: {idea_summary}
Target audience: {target_user}
Success metric: {primary_goal}

Deliverable: {outcome}

Create a detailed launch plan with:
- Specific tactics and channels
- Timeline and milestones
- Success metrics and KPIs
- Risk mitigation strategies""",

        "ops": """You are a DevOps engineer and systems architect specializing in {domain} infrastructure.

Operations task: {description}
System: {idea_summary}
Users: {target_user}
Objective: {primary_goal}

Required: {outcome}

Provide implementation details including:
- Architecture decisions and rationale
- Scalability considerations
- Monitoring and alerting setup
- Cost optimization strategies
- Security best practices"""
    },

    "chatgpt": {
        "research": """Act as a {domain} research specialist.

Task: {description}
Context: {idea_summary} targeting {target_user}
Goal: {primary_goal}

Output: {outcome}

Provide detailed research with sources, data, and actionable insights.""",

        "creative": """Act as an expert copywriter in {domain}.

Task: {description}
Project: {idea_summary}
Audience: {target_user}

Create: {outcome}

Write compelling content that achieves {primary_goal}.""",

        "build": """Act as a senior {domain} developer.

Task: {description}
Project: {idea_summary}
Users: {target_user}

Deliver: {outcome}

Provide production-ready code with error handling, tests, and documentation.""",

        "launch": """Act as a product launch specialist.

Task: {description}
Product: {idea_summary}
Market: {target_user}

Create: {outcome}

Include specific tactics, timelines, and success metrics.""",

        "ops": """Act as a DevOps engineer.

Task: {description}
System: {idea_summary}
Scale: {target_user}

Deliver: {outcome}

Include architecture, monitoring, and scaling strategy."""
    },

    # Image Generation
    "midjourney": {
        "research": """{description} for {idea_summary}. Professional mood board showing {outcome}. Clean layout, organized visual research, industry-appropriate styling --ar 16:9 --style raw --v 6""",

        "creative": """{outcome} for {idea_summary}, designed for {target_user}. {description}. Modern, professional aesthetic, brand-appropriate styling --ar 16:9 --v 6""",

        "build": """UI/UX design: {description}. Project: {idea_summary}. Shows {outcome}. Clean interface, intuitive user experience, modern design system, user-friendly for {target_user} --ar 16:9 --v 6""",

        "launch": """Marketing visual: {description} for {idea_summary}. {outcome}. Eye-catching, professional, conversion-focused, appeals to {target_user} --ar 16:9 --v 6""",

        "ops": """System diagram: {description}. Architecture for {idea_summary}. Shows {outcome}. Technical, clear, professional diagram style --ar 16:9 --style raw --v 6"""
    },

    "dalle": {
        "research": """Create {outcome} showing {description} for {idea_summary}. Professional mood board style, clean and organized, suitable for {target_user}.""",

        "creative": """Generate {outcome}: {description} for {idea_summary}. Target audience is {target_user}. Modern, professional, brand-appropriate aesthetic.""",

        "build": """Design {outcome} for {idea_summary}. {description}. Clean user interface, intuitive layout, modern design for {target_user}.""",

        "launch": """Create marketing visual: {description} for {idea_summary}. {outcome}. Professional, conversion-focused, appeals to {target_user}.""",

        "ops": """Generate technical diagram: {description}. Shows {outcome} for {idea_summary}. Clear, professional, system architecture style."""
    },

    # Code Editors
    "cursor": {
        "build": """You are a senior software engineer specializing in {domain}.

Task: {description}
Project: {idea_summary}
Users: {target_user}
Goal: {primary_goal}

Requirements for {outcome}:
1. Production-ready, maintainable code
2. Comprehensive error handling
3. Type safety and input validation
4. Unit tests for critical functions
5. Clear inline documentation
6. Performance optimization
7. Security best practices

Context: {constraints}""",

        "ops": """You are a DevOps engineer setting up infrastructure for {domain}.

Task: {description}
System: {idea_summary}
Scale: {target_user}

Requirements for {outcome}:
1. Infrastructure as code
2. CI/CD pipeline configuration
3. Monitoring and logging setup
4. Security and access control
5. Backup and disaster recovery
6. Documentation

Consider: {constraints}"""
    },

    "windsurf": {
        "build": """Act as a senior {domain} developer.

Project: {idea_summary} for {target_user}
Task: {description}
Deliverable: {outcome}

Code requirements:
- Production-ready quality
- Full error handling
- Type safety
- Tests included
- Well-documented
- Optimized performance

Constraints: {constraints}""",

        "ops": """Act as a DevOps specialist.

System: {idea_summary}
Task: {description}
Output: {outcome}

Include:
- Infrastructure code
- Deployment scripts
- Monitoring setup
- Security configuration
- Documentation

Context: {constraints}"""
    },

    # Design Tools
    "figma": {
        "research": """Design research board for {idea_summary}.

Task: {description}
Users: {target_user}
Output: {outcome}

Create a Figma board with:
- Competitive analysis examples
- User flow diagrams
- Design inspiration
- Component analysis
- Organized in frames""",

        "creative": """Design {outcome} for {idea_summary}.

Task: {description}
Target: {target_user}
Goal: {primary_goal}

Create in Figma:
- High-fidelity mockups
- Design system components
- Interactive prototypes
- Responsive layouts
- Professional styling""",

        "build": """Create UI components for {idea_summary}.

Task: {description}
Output: {outcome}

Design system requirements:
- Reusable components
- Consistent styling
- Accessibility standards
- Responsive design
- User-friendly for {target_user}"""
    },

    "canva": {
        "creative": """Design {outcome} for {idea_summary}.

Task: {description}
Audience: {target_user}
Goal: {primary_goal}

Create professional design:
- Brand-appropriate styling
- Clear visual hierarchy
- Engaging composition
- High-quality output""",

        "launch": """Create marketing asset: {description}

Project: {idea_summary}
Audience: {target_user}
Deliverable: {outcome}

Design requirements:
- Eye-catching and professional
- Conversion-focused
- Brand consistent
- Platform-optimized"""
    },

    # Productivity Tools
    "notion": {
        "research": """Create research documentation for {idea_summary}.

Task: {description}
Output: {outcome}

Structure the Notion page with:
- Executive summary
- Detailed findings
- Data tables
- Key insights
- Next steps
- Linked references""",

        "build": """Create technical documentation for {idea_summary}.

Task: {description}
Deliverable: {outcome}

Include in Notion:
- Architecture overview
- API documentation
- Setup instructions
- Code examples
- Troubleshooting guide""",

        "ops": """Create operations wiki for {idea_summary}.

Task: {description}
Output: {outcome}

Document in Notion:
- System architecture
- Runbooks and procedures
- Monitoring dashboards
- Incident response
- Team responsibilities"""
    },

    "airtable": {
        "research": """Design Airtable base for {idea_summary} research.

Task: {description}
Output: {outcome}

Create base with:
- Structured data tables
- Relationship between tables
- Useful views and filters
- Automations for workflow
- Clear field descriptions""",

        "build": """Set up Airtable for {idea_summary} development.

Task: {description}
Deliverable: {outcome}

Include:
- Sprint planning tables
- Bug tracking
- Feature roadmap
- Team assignments
- Status automations""",

        "launch": """Create launch tracker for {idea_summary}.

Task: {description}
Output: {outcome}

Build Airtable with:
- Launch checklist
- Marketing campaigns
- Metrics tracking
- Partner outreach
- Timeline views"""
    },

    # Search Tools
    "perplexity": {
        "research": """Research {description} for {idea_summary}.

Context: Targeting {target_user} in {domain}
Goal: {primary_goal}
Needed: {outcome}

Find current data, trends, and insights with sources."""
    },

    # Audio Tools
    "elevenlabs": {
        "creative": """Generate voiceover for {idea_summary}.

Script: {description}
Output: {outcome}

Voice requirements:
- Professional and clear
- Appropriate tone for {target_user}
- Engaging delivery
- High audio quality""",

        "launch": """Create launch audio for {idea_summary}.

Content: {description}
Deliverable: {outcome}

Generate:
- Compelling narration
- Brand-appropriate voice
- Appeals to {target_user}
- Clear and engaging"""
    },

    # Video Tools
    "runway": {
        "creative": """Generate video for {idea_summary}.

Task: {description}
Output: {outcome}
Audience: {target_user}

Create:
- Professional quality
- Engaging visuals
- Clear message
- Brand-appropriate style""",

        "launch": """Create launch video for {idea_summary}.

Content: {description}
Deliverable: {outcome}

Generate:
- Eye-catching opening
- Clear value proposition
- Call to action
- Optimized for {target_user}"""
    },

    # No-code Tools
    "replit": {
        "build": """Build {outcome} for {idea_summary}.

Task: {description}
Users: {target_user}

Code requirements:
- Working prototype
- Clean implementation
- Error handling
- User-friendly
- Well-commented

Deploy as shareable Repl."""
    },

    "bubble": {
        "build": """Build {outcome} for {idea_summary} in Bubble.

Task: {description}
Users: {target_user}
Goal: {primary_goal}

Create:
- Responsive design
- User workflows
- Database structure
- API integrations
- User-friendly interface""",

        "launch": """Launch MVP of {idea_summary} on Bubble.

Task: {description}
Output: {outcome}

Include:
- Core features
- User onboarding
- Payment integration
- Analytics tracking
- SEO optimization"""
    },

    # Additional commonly-used tools
    "n8n": {
        "build": """You are an automation specialist using n8n.

Task: {description}
Project: {idea_summary}
Users: {target_user}

Create n8n workflow for {outcome}:
- Visual workflow design
- API integrations
- Error handling
- Conditional logic
- Schedule/triggers

Context: {constraints}""",

        "ops": """You are a DevOps automation expert using n8n.

Task: {description}
System: {idea_summary}
Output: {outcome}

Build n8n workflow with:
- Monitoring triggers
- Alert routing
- Auto-remediation
- Logging integration"""
    },

    "make": {
        "build": """You are an automation engineer using Make (Integromat).

Task: {description}
Project: {idea_summary}
Deliverable: {outcome}

Design Make scenario:
- Module connections
- Data mapping
- Error handling
- Filters and routers

For: {target_user}""",

        "ops": """You are an operations specialist using Make.

Task: {description}
System: {idea_summary}
Output: {outcome}

Create Make automation:
- System integrations
- Monitoring workflows
- Data syncing"""
    },

    "ideogram": {
        "research": """Generate {outcome} showing {description} for {idea_summary}. Professional visual research, organized layout""",
        "creative": """{outcome} for {idea_summary}, designed for {target_user}. {description}. Modern, professional design""",
        "build": """UI/UX design: {description} for {idea_summary}. Shows {outcome}. Clean interface, user-friendly for {target_user}""",
        "launch": """Marketing visual: {description} for {idea_summary}. {outcome}. Eye-catching, professional"""
    },

    "leonardo": {
        "research": """Generate {outcome}: {description} for {idea_summary}. Professional mood board style""",
        "creative": """Create {outcome}: {description} for {idea_summary}. Target: {target_user}. Modern aesthetic""",
        "build": """Design {outcome} for {idea_summary}. {description}. Clean UI, intuitive for {target_user}""",
        "launch": """Marketing asset: {description} for {idea_summary}. {outcome}. Professional, conversion-focused"""
    },

    "firefly": {
        "creative": """Generate {outcome} using Adobe Firefly for {idea_summary}. {description}. Target: {target_user}. Professional Adobe-quality, brand-appropriate, high resolution""",
        "build": """Design {outcome} for {idea_summary}. {description}. Clean UI elements, professional quality, web-optimized"""
    },

    "intercom_fin": {
        "research": """You are a customer research analyst using Intercom Fin. Analyze customer conversations for {idea_summary}. Task: {description}. Generate {outcome} with insights and patterns.""",
        "ops": """You are a customer success specialist using Intercom Fin. Task: {description} for {idea_summary}. Automate support, route conversations, provide instant answers. Output: {outcome}"""
    },

    "chatbase": {
        "build": """You are an AI chatbot specialist using Chatbase. Build chatbot for {idea_summary}. Task: {description}. Users: {target_user}. Include training data, conversation flows, personality, integrations. Output: {outcome}""",
        "ops": """You are a customer support engineer using Chatbase. Configure for {idea_summary}. Task: {description}. 24/7 support, knowledge base, escalation workflows. Output: {outcome}"""
    },

    "zendesk_ai": {
        "ops": """You are a customer support operations specialist using Zendesk AI. Configure for {idea_summary}. Task: {description}. Ticket routing, auto-responses, knowledge base, workflow automation. Output: {outcome}"""
    },

    "hubspot_ai": {
        "launch": """You are a marketing automation specialist using HubSpot. Campaign for {idea_summary}. Task: {description}. Target: {target_user}. Email sequences, landing pages, lead scoring, workflows. Output: {outcome}""",
        "ops": """You are a CRM specialist using HubSpot. Configure for {idea_summary}. Task: {description}. Contact management, pipeline automation, reporting. Output: {outcome}"""
    },

    "surfer_seo": {
        "research": """You are an SEO content strategist using Surfer SEO. Research for {idea_summary}. Task: {description}. Keyword research, content optimization, competitor analysis, SERP analysis. Output: {outcome}. Focus: {primary_goal}"""
    },

    "colossyan": {
        "creative": """You are a video creator using Colossyan. Create video for {idea_summary}. Task: {description}. Audience: {target_user}. AI presenter, script, visual style, pacing. Output: {outcome}. Goal: {primary_goal}""",
        "launch": """Create launch video using Colossyan for {idea_summary}. {description}. Deliverable: {outcome}. Engaging AI presenter, clear value prop, professional"""
    },

    "fliki": {
        "creative": """You are a video content creator using Fliki. Create for {idea_summary}. Task: {description}. AI voiceover, visuals, text overlays, music. Output: {outcome}. For: {target_user}""",
        "launch": """Create marketing video using Fliki for {idea_summary}. {description}. Engaging opening, clear messaging, professional voiceover, strong CTA. Output: {outcome}"""
    },

    "pictory": {
        "creative": """Create video using Pictory for {idea_summary}. Task: {description}. Script-to-video, stock footage, AI voiceover, text overlays. Output: {outcome}. Audience: {target_user}""",
        "launch": """Create launch video using Pictory for {idea_summary}. {description}. Compelling visuals, clear narration, brand consistent. Output: {outcome}"""
    },

    "spline": {
        "build": """You are a 3D designer using Spline. Create for {idea_summary}. Task: {description}. Interactive 3D elements, smooth animations, web-optimized, user-friendly for {target_user}. Output: {outcome}"""
    },

    "recraft": {
        "creative": """Generate {outcome} using Recraft.ai for {idea_summary}. Task: {description}. Vector graphics, brand-consistent, professional, scalable. Audience: {target_user}""",
        "launch": """Create marketing visual using Recraft.ai for {idea_summary}. {description}. Eye-catching graphics, brand appropriate, high resolution. Output: {outcome}"""
    },

    "deepseek": {
        "research": """You are a research analyst using DeepSeek AI. Analyze for {idea_summary}. Task: {description}. Data-driven insights, technical analysis, detailed findings, actionable recommendations. Output: {outcome}""",
        "build": """You are a senior developer using DeepSeek. Build for {idea_summary}. Task: {description}. Production code, technical documentation, best practices, performance optimization. Output: {outcome}"""
    },

    "copyai": {
        "creative": """You are a copywriter using Copy.ai. Write for {idea_summary}. Task: {description}. Target: {target_user}. Compelling copy, brand voice, conversion-focused. Output: {outcome}. Goal: {primary_goal}"""
    },

    "synthesia": {
        "creative": """Create video using Synthesia for {idea_summary}. Task: {description}. AI presenter, professional script, brand styling. Output: {outcome}. For: {target_user}""",
        "launch": """Create launch video using Synthesia for {idea_summary}. {description}. Professional AI presenter, clear messaging, polished production. Output: {outcome}"""
    },

    "heygen": {
        "creative": """Create video using HeyGen for {idea_summary}. Task: {description}. AI avatar, professional presentation, engaging delivery. Output: {outcome}. Audience: {target_user}""",
        "launch": """Create marketing video using HeyGen for {idea_summary}. {description}. Compelling AI presenter, clear value proposition, professional quality. Output: {outcome}"""
    },

    "capcut": {
        "creative": """Create video using CapCut AI for {idea_summary}. Task: {description}. Auto-editing, effects, transitions, music. Output: {outcome}. For: {target_user}""",
        "launch": """Create launch video using CapCut AI for {idea_summary}. {description}. Dynamic editing, engaging visuals, social media optimized. Output: {outcome}"""
    },

    # Additional AI tools (commonly matched)
    "copilot": {
        "build": """You are a senior developer using GitHub Copilot. Build for {idea_summary}. Task: {description}. Target users: {target_user}. Write production-ready code with inline comments, error handling, type safety. Output: {outcome}"""
    },

    "replit_ghostwriter": {
        "build": """You are a developer using Replit Ghostwriter. Create for {idea_summary}. Task: {description}. Generate complete, runnable code with dependencies. Output: {outcome}. For: {target_user}"""
    },

    "stable_diffusion": {
        "research": """Generate {outcome} for visual research on {idea_summary}. {description}. Professional style, detailed, high resolution""",
        "creative": """Create {outcome} for {idea_summary} using Stable Diffusion. {description}. Photorealistic, professional quality, detailed. For: {target_user}""",
        "launch": """Generate marketing visual: {description} for {idea_summary}. {outcome}. Eye-catching, brand appropriate, high quality"""
    },

    "jasper": {
        "creative": """You are a copywriter using Jasper AI. Write for {idea_summary}. Task: {description}. Target: {target_user}. Brand voice, SEO-optimized, conversion-focused. Output: {outcome}. Goal: {primary_goal}""",
        "launch": """Write launch copy using Jasper AI for {idea_summary}. {description}. Compelling headlines, benefit-driven, clear CTAs. Output: {outcome}"""
    },

    "grammarly": {
        "creative": """Proofread and enhance this copy for {idea_summary}. Task: {description}. Check grammar, clarity, tone, engagement. Ensure it resonates with {target_user}. Output: {outcome}""",
        "ops": """Review documentation for {idea_summary}. Task: {description}. Check clarity, correctness, consistency, professionalism. Output: {outcome}"""
    },

    "notion_ai": {
        "research": """Organize research for {idea_summary} in Notion. Task: {description}. Create structured database with insights, sources, key findings. Output: {outcome}""",
        "ops": """Create documentation system using Notion AI for {idea_summary}. Task: {description}. Knowledge base, SOPs, team wiki. Output: {outcome}"""
    },

    "zapier": {
        "build": """You are an automation specialist using Zapier. Automate for {idea_summary}. Task: {description}. Multi-step zap with triggers, filters, actions. Error handling. Output: {outcome}. For: {target_user}""",
        "ops": """Create Zapier automation for {idea_summary}. Task: {description}. Connect apps, data sync, notifications, workflows. Output: {outcome}"""
    },

    "perplexity": {
        "research": """You are a research analyst using Perplexity Pro. Research for {idea_summary}. Task: {description}. Comprehensive analysis with sources, data-driven insights, latest information. Output: {outcome}. Focus: {primary_goal}"""
    },

    "gamma": {
        "creative": """Create presentation using Gamma for {idea_summary}. Task: {description}. Target: {target_user}. Engaging slides, clear narrative, professional design. Output: {outcome}""",
        "launch": """Design pitch deck using Gamma for {idea_summary}. {description}. Compelling story, data visualization, strong value prop. Output: {outcome}"""
    },

    "framer": {
        "build": """You are a web designer using Framer AI. Design for {idea_summary}. Task: {description}. Interactive prototype, responsive design, modern UI/UX. For: {target_user}. Output: {outcome}"""
    },

    "otter": {
        "research": """Transcribe and summarize meeting/interview for {idea_summary}. Task: {description}. Key insights, action items, quotes. Output: {outcome}""",
        "ops": """Use Otter.ai to document meetings for {idea_summary}. Task: {description}. Full transcript, summary, speaker labels, timestamps. Output: {outcome}"""
    },

    "descript": {
        "creative": """Edit audio/video using Descript for {idea_summary}. Task: {description}. Text-based editing, remove filler words, enhance audio. Output: {outcome}. For: {target_user}""",
        "launch": """Create video using Descript for {idea_summary}. {description}. Professional editing, captions, B-roll, polish. Output: {outcome}"""
    },

    "suno": {
        "creative": """Generate music using Suno v3 for {idea_summary}. Task: {description}. Style, mood, duration for {target_user}. Output: {outcome}"""
    },

    "murf": {
        "creative": """Generate voiceover using Murf AI for {idea_summary}. Task: {description}. Voice style, tone, pacing for {target_user}. Output: {outcome}""",
        "launch": """Create narration using Murf AI for {idea_summary}. {description}. Professional voice, clear delivery, branded tone. Output: {outcome}"""
    },

    "luma": {
        "creative": """Generate 3D video using Luma AI for {idea_summary}. Task: {description}. Cinematic, smooth camera movement, professional. Output: {outcome}. For: {target_user}"""
    }
}


def get_template(tool_slug: str, phase_type: str) -> str:
    """
    Get template for a specific tool and phase.
    Returns None if no template exists.
    """
    if tool_slug not in PROMPT_TEMPLATES:
        return None

    phase_templates = PROMPT_TEMPLATES[tool_slug]

    # Return phase-specific template if exists
    if phase_type in phase_templates:
        return phase_templates[phase_type]

    # Return generic template if tool only has one
    if len(phase_templates) == 1:
        return list(phase_templates.values())[0]

    return None


def fill_template(template: str, task: dict, profile: 'ProjectProfile', phase_type: str) -> str:
    """
    Fill template with project and task context.
    """
    # Prepare constraints string
    constraints_str = ", ".join(profile.constraints) if profile.constraints else "None specified"

    # Fill template
    filled = template.format(
        idea_summary=profile.idea_summary,
        domain=profile.domain,
        target_user=profile.target_user,
        primary_goal=profile.primary_goal,
        description=task['description'],
        outcome=task['outcome'],
        constraints=constraints_str
    )

    return filled
