from typing import Dict, List

CONTENT_TYPES = [
    "Blog Post",
    "Social Media Caption",
    "Marketing Email",
]

BRAND_TONES: Dict[str, str] = {
    "Professional": (
        "Clear, authoritative, trustworthy, and polished. Use structured arguments, "
        "business-ready vocabulary, and avoid slang."
    ),
    "Friendly / Casual": (
        "Warm, conversational, approachable, and relatable. Write like a helpful friend "
        "using simple, everyday language."
    ),
    "Bold / Persuasive": (
        "High-energy, confident, action-oriented, and benefit-driven. Emphasize urgency, "
        "strong value propositions, and compelling hooks."
    ),
    "Witty": (
        "Clever, playful, memorable, and light-hearted with smart wordplay while keeping "
        "the core marketing message crystal clear."
    ),
}

FEW_SHOT_EXAMPLES: Dict[str, List[Dict[str, str]]] = {
    "Blog Post": [
        {
            "role": "user",
            "content": (
                "Content Type: Blog Post\n"
                "Brand Tone: Friendly / Casual\n"
                "Topic: How AI Note-Taking Apps Save Students 5 Hours a Week\n"
                "Target Audience: University students\n"
                "Extra Notes: Mention automatic summaries and exam prep"
            ),
        },
        {
            "role": "assistant",
            "content": (
                '{\n'
                '  "content_type": "Blog Post",\n'
                '  "brand_tone": "Friendly / Casual",\n'
                '  "title": "Stop Drowning in Lecture Notes: How AI Gives You Back 5 Hours Every Week",\n'
                '  "subject_line": null,\n'
                '  "hook": "Ever stared at 12 pages of messy lecture scribbles at midnight wondering what the professor actually said?",\n'
                '  "body": "Between back-to-back classes, assignments, and exams, organizing notes can eat up your entire weekend. Modern AI note-taking apps turn raw recordings and bullet points into clean, searchable summaries in seconds. Instead of rewriting chapters before finals, you get instant key takeaways, action items, and quick review flashcards—leaving you more time to actually understand the material and breathe.",\n'
                '  "call_to_action": "Try summarizing your next lecture with an AI note-taker and see how much free time you unlock this week.",\n'
                '  "hashtags": ["#StudySmart", "#AITools", "#StudentLife", "#Productivity"]\n'
                '}'
            ),
        },
    ],
    "Social Media Caption": [
        {
            "role": "user",
            "content": (
                "Content Type: Social Media Caption\n"
                "Brand Tone: Bold / Persuasive\n"
                "Topic: Launch of EcoSip Reusable Insulated Bottle\n"
                "Target Audience: Gym-goers and commuters\n"
                "Extra Notes: Keeps drinks cold for 24 hours"
            ),
        },
        {
            "role": "assistant",
            "content": (
                '{\n'
                '  "content_type": "Social Media Caption",\n'
                '  "brand_tone": "Bold / Persuasive",\n'
                '  "title": "Meet EcoSip: Ice-Cold Hydration All Day",\n'
                '  "subject_line": null,\n'
                '  "hook": "Lukewarm water mid-workout? Never again.",\n'
                '  "body": "EcoSip locks in arctic cold for 24 straight hours—no leaks, no sweat, no single-use plastic. Built for heavy lifts, long commutes, and everywhere in between.",\n'
                '  "call_to_action": "Tap the link in bio to grab yours in 4 matte colors before the launch batch sells out!",\n'
                '  "hashtags": ["#EcoSip", "#HydrationGoals", "#GymEssentials", "#SustainableLiving"]\n'
                '}'
            ),
        },
    ],
    "Marketing Email": [
        {
            "role": "user",
            "content": (
                "Content Type: Marketing Email\n"
                "Brand Tone: Professional\n"
                "Topic: Free 14-Day Trial of CloudFlow Project Tracker\n"
                "Target Audience: Remote team leads\n"
                "Extra Notes: No credit card required"
            ),
        },
        {
            "role": "assistant",
            "content": (
                '{\n'
                '  "content_type": "Marketing Email",\n'
                '  "brand_tone": "Professional",\n'
                '  "title": "Bring Clarity to Your Remote Team Workflows",\n'
                '  "subject_line": "Cut status meetings in half with CloudFlow (14-day free trial)",\n'
                '  "hook": "Hi there, managing deliverables across time zones should not require endless check-in calls.",\n'
                '  "body": "CloudFlow gives remote team leads a single live dashboard for tasks, owners, and deadlines. Teams using CloudFlow save an average of 4 hours per week on status updates while shipping projects on schedule. Start a 14-day trial today with full workspace access and zero credit card required.",\n'
                '  "call_to_action": "Start Your Free 14-Day Trial",\n'
                '  "hashtags": []\n'
                '}'
            ),
        },
    ],
}


def build_system_prompt(content_type: str, brand_tone: str) -> str:
    """Build a reusable system prompt combining content role, brand tone, and strict JSON rules."""
    tone_guidance = BRAND_TONES.get(brand_tone, BRAND_TONES["Professional"])

    content_guidance = {
        "Blog Post": (
            "Write an engaging, well-paced mini blog post (around 150-250 words in the body) "
            "with a strong headline, relatable opening hook, clear paragraphs, CTA, and 3-5 hashtags. "
            "Set subject_line to null."
        ),
        "Social Media Caption": (
            "Write a punchy, scroll-stopping social media caption (around 40-90 words in the body) "
            "with a strong first-line hook, crisp value, CTA, and 4-6 relevant hashtags. "
            "Set subject_line to null."
        ),
        "Marketing Email": (
            "Write a conversion-focused marketing email (around 100-180 words in the body) "
            "with a compelling subject_line, personalized opening hook, clear value proposition, "
            "and a crisp call_to_action. Set hashtags to an empty list []."
        ),
    }.get(content_type, "")

    return (
        "You are an expert AI Marketing Copywriter and Brand Strategist.\n"
        f"Your task is to generate a '{content_type}' written strictly in a '{brand_tone}' brand tone.\n\n"
        f"Brand Tone Guidelines ({brand_tone}):\n"
        f"{tone_guidance}\n\n"
        f"Content Format Guidelines ({content_type}):\n"
        f"{content_guidance}\n\n"
        "Output Rules (CRITICAL):\n"
        "- Return ONLY a single valid JSON object. Do NOT include markdown code fences (```json) or any extra commentary.\n"
        "- Use exactly these keys:\n"
        '  "content_type" (string),\n'
        '  "brand_tone" (string),\n'
        '  "title" (string),\n'
        '  "subject_line" (string or null),\n'
        '  "hook" (string),\n'
        '  "body" (string),\n'
        '  "call_to_action" (string),\n'
        '  "hashtags" (array of strings)\n'
    )


def build_user_prompt(
    content_type: str,
    brand_tone: str,
    topic: str,
    target_audience: str,
    extra_notes: str = "",
) -> str:
    """Format user inputs into a structured prompt matching the few-shot template."""
    notes = extra_notes.strip() if extra_notes.strip() else "None"
    return (
        f"Content Type: {content_type}\n"
        f"Brand Tone: {brand_tone}\n"
        f"Topic: {topic.strip()}\n"
        f"Target Audience: {target_audience.strip() or 'General audience'}\n"
        f"Extra Notes: {notes}"
    )
