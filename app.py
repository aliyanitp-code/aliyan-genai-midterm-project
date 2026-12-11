import json
import streamlit as st

from generator import generate_marketing_content
from prompts import (
    BRAND_TONES,
    CONTENT_TYPES,
    FEW_SHOT_EXAMPLES,
    build_system_prompt,
)

st.set_page_config(
    page_title="AI Content Generator | Prompt Templates",
    page_icon="✍️",
    layout="wide",
)

st.title("✍️ AI Marketing Content Generator")
st.caption(
    "Reusable System Prompts • Few-Shot Examples • Brand Tone Control • Structured JSON Output"
)

with st.sidebar:
    st.header("⚙️ Content Settings")
    content_type = st.selectbox("Content Type", CONTENT_TYPES)
    brand_tone = st.selectbox("Brand Tone", list(BRAND_TONES.keys()))
    st.info(f"**Tone Style:** {BRAND_TONES[brand_tone]}")

    temperature = st.slider(
        "Creativity (Temperature)",
        min_value=0.0,
        max_value=1.2,
        value=0.7,
        step=0.1,
        help="Lower values are more focused; higher values are more creative.",
    )

    st.divider()
    st.markdown("**Project:** Bano Qabil GenAI Midterm (#7)")
    st.markdown("**Author:** Aliyan")

col_input, col_output = st.columns([1, 1.3], gap="large")

with col_input:
    st.subheader("📝 Brief Your AI Copywriter")
    with st.form("content_form"):
        topic = st.text_input(
            "Product / Topic *",
            placeholder="e.g., Launch of an AI Study Assistant App for Students",
        )
        target_audience = st.text_input(
            "Target Audience",
            placeholder="e.g., College students and self-learners",
        )
        extra_notes = st.text_area(
            "Key Points / Keywords (Optional)",
            placeholder="e.g., Free plan available, saves 5 hours per week, works on mobile",
            height=110,
        )
        submitted = st.form_submit_button("✨ Generate Content", use_container_width=True)

    with st.expander("🔍 Inspect Active System Prompt & Few-Shot Template"):
        st.markdown("**Active System Prompt:**")
        st.code(build_system_prompt(content_type, brand_tone), language="text")
        st.markdown("**Few-Shot Example Included for This Format:**")
        for msg in FEW_SHOT_EXAMPLES.get(content_type, []):
            st.markdown(f"**{msg['role'].title()}:**")
            lang = "json" if msg["role"] == "assistant" else "text"
            st.code(msg["content"], language=lang)

if submitted:
    if not topic.strip():
        st.warning("Please enter a Product or Topic first.")
    else:
        with st.spinner(f"Generating {brand_tone} {content_type}..."):
            try:
                result = generate_marketing_content(
                    content_type=content_type,
                    brand_tone=brand_tone,
                    topic=topic,
                    target_audience=target_audience,
                    extra_notes=extra_notes,
                    temperature=temperature,
                )
                st.session_state["last_result"] = result
            except Exception as exc:
                st.error(f"Generation failed: {exc}")

with col_output:
    st.subheader("📄 Generated Result")
    result = st.session_state.get("last_result")

    if result is None:
        st.info(
            "Fill in your topic on the left and click **Generate Content** to see both "
            "a clean preview and structured JSON output."
        )
    else:
        tab_preview, tab_json = st.tabs(["✨ Readable Preview", "🧱 Structured JSON"])

        with tab_preview:
            st.markdown(f"### {result.title}")
            st.caption(f"Format: **{result.content_type}** | Tone: **{result.brand_tone}**")

            if result.subject_line:
                st.markdown(f"**📧 Subject Line:** {result.subject_line}")

            st.markdown(f"**🪝 Hook:** {result.hook}")
            st.markdown("---")
            st.markdown(result.body)
            st.markdown("---")
            st.success(f"**🎯 Call to Action:** {result.call_to_action}")

            if result.hashtags:
                st.markdown("**🏷️ Hashtags:** " + " ".join(result.hashtags))

            formatted_text = (
                f"Title: {result.title}\n"
                + (f"Subject Line: {result.subject_line}\n" if result.subject_line else "")
                + f"Format: {result.content_type} | Tone: {result.brand_tone}\n\n"
                + f"Hook:\n{result.hook}\n\n"
                + f"Body:\n{result.body}\n\n"
                + f"Call to Action:\n{result.call_to_action}\n"
                + (f"\nHashtags: {' '.join(result.hashtags)}\n" if result.hashtags else "")
            )
            st.download_button(
                label="⬇️ Download Text (.txt)",
                data=formatted_text,
                file_name="generated_content.txt",
                mime="text/plain",
            )

        with tab_json:
            json_str = json.dumps(result.model_dump(), indent=2, ensure_ascii=False)
            st.json(result.model_dump())
            st.download_button(
                label="⬇️ Download JSON (.json)",
                data=json_str,
                file_name="generated_content.json",
                mime="application/json",
            )
