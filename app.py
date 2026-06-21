#Use streamlit run app.py to run the app == streamlit run app.py
#pip install google-genai, pip install pillow, pip install streamlit, pip install python-dotenv
#Or py -m pip install streamlit google-genai pillow
#Crate a Web app
import os
import streamlit as st
from google import genai
from PIL import Image
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("API_KEY")
#print("API KEY:", api_key)

if not api_key:
    st.error("API key not found. Check your .env file.")
    st.stop()

client = genai.Client(api_key=api_key)


st.set_page_config(page_title="Marketing Chatbot")
st.subheader("Use case: Marketing content generation & query filtering")

st.write("Example Questions:")
st.write("- Create an Instagram campaign for a fitness brand")
st.write("- Suggest marketing strategies for a new cafe")
st.write("- Write ad copy for a tech startup")


st.title("AI Marketing Assistant")

# Store conversation history/ Conversation Dictionary
if "Conversation_History" not in st.session_state:
    st.session_state.Conversation_History = []

# Display the conversation in chat format
for message in st.session_state.Conversation_History:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

uploaded_file = st.file_uploader("Upload an image", type=["png", "jpg", "jpeg"])

# create the chat box at the bottom
prompt = st.chat_input("Ask something...")

if prompt:
    # Show user message
    st.session_state.Conversation_History.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    contents = [prompt]

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_container_width=True)#show image in UI

    contents.append(image)#Image prompt added


#  System instruction (controls AI behaviour)
def is_marketing_query(prompt):
    filter_prompt = f"""
    Determine if the following user query is related to marketing.
    
    
    Marketing includes topics like:
    - advertising
    - branding
    - digital marketing
    - social media marketing
    - SEO
    - SAP
    - sales strategies
    - customer engagement
    - market research


    Respond ONLY with YES or NO.

    Query: "{prompt}"
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=filter_prompt
    )

    return "YES" in response.text.upper()


def generate_marketing_response(contents):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=contents
    )

    return response.text

    # Show AI message

if prompt:
    if not is_marketing_query(prompt):
        reply = "I only handle marketing-related queries."
    else:
        reply = generate_marketing_response(contents)

    st.session_state.history.append({"role": "assistant", "content": reply})

    with st.chat_message("assistant"):
        st.markdown(reply)
