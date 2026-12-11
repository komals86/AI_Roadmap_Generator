import streamlit as st
from groq import Groq
import os

st.set_page_config(
    page_title="AI Learning Roadmap Generator",
    page_icon="📚",
    layout="wide"
)

# Get Groq API key
def get_groq_client():
    try:
        api_key = st.secrets["GROQ_API_KEY"]
    except Exception:
        api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("Groq API key is missing. Please add it in Streamlit Secrets.")

    return Groq(api_key=api_key)


# Generate learning roadmap
def generate_roadmap(skill, level, duration, daily_hours):

    if not skill.strip():
        raise ValueError("Please enter a skill you want to learn.")

    days = {
        "2 Weeks": 14,
        "1 Month": 30,
        "3 Months": 90,
        "6 Months": 180
    }

    total_days = days[duration]
    total_hours = total_days * daily_hours

    client = get_groq_client()

    prompt = f"""
    Create a personalized learning roadmap.

    Skill: {skill}
    Current Level: {level}
    Learning Duration: {duration}
    Daily Study Hours: {daily_hours}
    Total Available Study Hours: {total_hours}

    Include:

    1. Learning objectives
    2. Learning phases with time allocation
    3. Topics to study in each phase
    4. Practical exercises
    5. Hands-on projects
    6. Free learning resources with links
    7. Weekly study schedule
    8. Final project
    9. Expected learning outcomes

    Important:
    - Make the roadmap realistic for the selected duration.
    - Consider the learner's current knowledge level.
    - Keep the total workload within the available study hours.
    - Use simple language and clear headings.
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You are an expert personalized learning roadmap planner."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.4,
        max_tokens=5000
    )

    roadmap = response.choices[0].message.content

    return roadmap, total_hours


# Application interface
st.title("📚 AI-Powered Personalized Learning Roadmap Generator")

st.write(
    "Create a personalized learning plan based on your skill, "
    "current knowledge, available time, and daily study hours."
)

st.divider()

col1, col2 = st.columns(2)

with col1:
    skill = st.text_input(
        "What skill do you want to learn?",
        placeholder="Example: Python, Digital Marketing, Excel"
    )

    level = st.selectbox(
        "Select your current knowledge level",
        ["Beginner", "Intermediate", "Have Good Knowledge"]
    )

with col2:
    duration = st.selectbox(
        "How much time do you have?",
        ["2 Weeks", "1 Month", "3 Months", "6 Months"]
    )

    daily_hours = st.selectbox(
        "How many hours can you study daily?",
        [1, 2, 3, 5]
    )

st.divider()

if st.button("🚀 Generate My Learning Roadmap", type="primary"):

    if not skill.strip():
        st.warning("Please enter a skill first.")

    else:
        try:
            with st.spinner("Creating your personalized roadmap..."):

                roadmap, total_hours = generate_roadmap(
                    skill,
                    level,
                    duration,
                    daily_hours
                )

            st.success("Your learning roadmap is ready!")

            st.metric("Total Available Study Hours", total_hours)

            st.markdown(roadmap)

            st.download_button(
                label="📥 Download Your Roadmap",
                data=roadmap,
                file_name="my_learning_roadmap.md",
                mime="text/markdown"
            )

        except ValueError as e:
            st.error(str(e))

        except Exception:
            st.error(
                "Something went wrong while generating your roadmap. "
                "Please check your Groq API key and try again."
            )

st.divider()

st.caption("AI-Powered Personalized Learning Roadmap Generator")
