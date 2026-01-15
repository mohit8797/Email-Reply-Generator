# from dotenv import load_dotenv
# import os

# load_dotenv(".env", override=True)
# import streamlit as st
# from llm import get_llm
# from prompt_template import email_reply_prompt

# # Initialize Gemini LLM
# llm = get_llm()

# st.set_page_config(page_title="AI Email Reply Generator")
# st.title("📧 AI Email Reply Generator")

# email_text = st.text_area("Paste the received email here:")

# tone = st.selectbox(
#     "Select reply tone:",
#     ["Professional", "Friendly", "Apology"]
# )

# length = st.selectbox(
#     "Select reply length:",
#     ["Short", "Medium", "Detailed"]
# )

# if st.button("Generate Reply"):
#     if email_text.strip() == "":
#         st.warning("Please enter an email")
#     else:
#         prompt = email_reply_prompt.format(
#             tone=tone,
#             length=length,
#             email=email_text
#         )

#         response = llm.invoke(prompt)

#         st.subheader("Generated Reply")
#         st.success(response.content)

# import streamlit as st
# from llm import generate_email_reply
# from prompt_template import email_reply_prompt

# # ---------------------------
# # Page Config
# # ---------------------------
# st.set_page_config(
#     page_title="Email Reply Generator",
#     page_icon="📧",
#     layout="centered"
# )

# # ---------------------------
# # Custom CSS for UI
# # ---------------------------
# st.markdown(
#     """
#     <style>
#     /* Main background */
#     .stApp {
#         background: linear-gradient(
#             135deg,
#             #A1FFCE 0%,
#             #FAFFD1 50%,
#             #FFD1DC 100%
#         );
#         background-attachment: fixed;
#     }

#     /* Card container */
#     .card {
#         background-color: #ffffffcc;
#         padding: 25px;
#         border-radius: 20px;
#         box-shadow: 0px 10px 25px rgba(0,0,0,0.1);
#         margin-bottom: 20px;
#     }

#     /* Title */
#     h1 {
#         color: #2E7D32;
#         text-align: center;
#         font-family: 'Comic Sans MS', cursive;
#     }

#     /* Subtitle */
#     .subtitle {
#         text-align: center;
#         font-size: 18px;
#         color: #4E342E;
#         margin-bottom: 20px;
#     }

#     /* Button */
#     div.stButton > button {
#         background-color: #FF7043;
#         color: white;
#         border-radius: 12px;
#         height: 3em;
#         width: 100%;
#         font-size: 16px;
#         font-weight: bold;
#     }

#     div.stButton > button:hover {
#         background-color: #F4511E;
#     }
#     </style>
#     """,
#     unsafe_allow_html=True
# )

# # ---------------------------
# # Cartoon Banner Image
# # ---------------------------
# st.image(
#     "https://plus.unsplash.com/premium_photo-1681943258709-9137146aa2bf?q=80&w=1384&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D",
#     use_container_width=True
# )

# # ---------------------------
# # Title Section
# # ---------------------------
# st.markdown("<h1>📧 Email Reply Generator</h1>", unsafe_allow_html=True)
# st.markdown(
#     "<div class='subtitle'>A friendly AI that writes polite replies for you 🐶🌳🌈</div>",
#     unsafe_allow_html=True
# )

# # ---------------------------
# # Input Card
# # ---------------------------
# st.markdown("<div class='card'>", unsafe_allow_html=True)

# email_input = st.text_area(
#     "📩 Paste the email you received:",
#     height=180,
#     placeholder="Hi Mohit, just checking in to see how you're doing..."
# )

# st.markdown("</div>", unsafe_allow_html=True)

# # ---------------------------
# # Generate Button
# # ---------------------------
# if st.button("✨ Generate Cute Reply"):
#     if not email_input.strip():
#         st.warning("🐣 Please enter an email first!")
#     else:
#         with st.spinner("🧠 Thinking like a friendly animal assistant..."):
#             prompt = email_reply_prompt.format(email=email_input)
#             reply = generate_email_reply(prompt)

#         # ---------------------------
#         # Output Card
#         # ---------------------------
#         st.markdown("<div class='card'>", unsafe_allow_html=True)
#         st.subheader("💌 Generated Reply")
#         st.text_area("", reply, height=280)
#         st.markdown("</div>", unsafe_allow_html=True)

# # ---------------------------
# # Footer
# # ---------------------------
# st.markdown(
#     "<center>🌿 Made with ❤️ using Gemini AI & Streamlit 🌿</center>",
#     unsafe_allow_html=True
# )


import streamlit as st
from llm import generate_email_reply
from prompt_template import email_reply_prompt

# ---------------------------
# Page Config
# ---------------------------
st.set_page_config(
    page_title="Email Reply Generator",
    page_icon="📧",
    layout="centered"
)

# ---------------------------
# Simple CSS
# ---------------------------
st.markdown(
    """
    <style>
    .banner img {
        max-height: 220px;
        object-fit: cover;
        border-radius: 12px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------------------------
# Small Banner Image
# ---------------------------
st.markdown("<div class='banner'>", unsafe_allow_html=True)
# st.image(
#     "https://plus.unsplash.com/premium_photo-1681943258709-9137146aa2bf?q=80&w=1384&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D",
#     use_container_width=True
# )
st.markdown("</div>", unsafe_allow_html=True)

# ---------------------------
# Title
# ---------------------------
st.title("📧 Email Reply Generator")
st.caption("Generate simple and polite email replies using AI")

# ---------------------------
# Inputs
# ---------------------------
email_input = st.text_area(
    "📩 Received Email",
    height=150,
    placeholder="Hi Mohit, how are you doing?"
)

tone = st.selectbox(
    "✍️ Reply Tone",
    ["Professional", "Friendly"]
)

domain = st.selectbox(
    "🏷️ Email Domain",
    ["General", "College", "Work", "Personal"]
)

reply_as_before = st.checkbox("Reply similar to previous email")

# ---------------------------
# Generate Button
# ---------------------------
if st.button("Generate Reply"):
    if not email_input.strip():
        st.warning("Please enter an email first")
    else:
        with st.spinner("Generating reply..."):
            prompt = email_reply_prompt.format(
                email=email_input,
                tone=tone,
                domain=domain,
                reply_style="similar" if reply_as_before else "fresh"
            )
            reply = generate_email_reply(prompt)

        st.subheader("✅ Generated Reply")
        st.text_area("", reply, height=220)

# ---------------------------
# Footer
# ---------------------------
st.caption("Made with ❤️ using Streamlit & Gemini")