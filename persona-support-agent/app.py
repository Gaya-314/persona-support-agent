import streamlit as st
from pathlib import Path

# -------------------------
# RAG Retrieval Function
# -------------------------
def retrieve_context(query):

    docs = []

    for file in Path("data").glob("*.txt"):

        content = open(file, encoding="utf-8").read()

        for word in query.lower().split():

            if word in content.lower():

                docs.append({
                    "source": file.name,
                    "content": content
                })

                break

    return docs

# -------------------------
# UI
# -------------------------
st.set_page_config(page_title="Persona Support Agent")

st.title("🤖 Persona-Adaptive Customer Support Agent")

message = st.text_input("Enter Customer Message")

if message:

    text = message.lower()

    # Persona Detection
    if any(word in text for word in ["api", "token", "header", "database", "code"]):
        persona = "Technical Expert"

    elif any(word in text for word in ["refund", "billing", "duplicate", "urgent", "nothing works"]):
        persona = "Frustrated User"

    else:
        persona = "Business Executive"

    st.success(f"Detected Persona: {persona}")

    # Retrieval
    docs = retrieve_context(message)

    if docs:

        st.subheader("📄 Retrieved Sources")

        for doc in docs:

            st.write("Source:", doc["source"])

            st.info(doc["content"])

        # Adaptive Response
        st.subheader("🤖 Adaptive Response")

        doc = docs[0]

        if persona == "Technical Expert":

            response = f"""
Technical Analysis:

Source: {doc['source']}

{doc['content']}

Recommended Actions:
- Verify configurations
- Check logs
- Validate API credentials
"""

        elif persona == "Frustrated User":

            response = f"""
I understand your frustration.

Please try the following:

{doc['content']}

If the issue continues, our support team will assist you further.
"""

        else:

            response = f"""
Business Summary

Issue identified using:

{doc['source']}

Business Impact:
Minimal to Moderate

Estimated Resolution:
24-48 Hours
"""

        st.write(response)

    else:

        st.error("No Relevant Information Found")

        st.subheader("🚨 Escalation")

        st.json({
            "persona": persona,
            "issue": message,
            "recommendation": "Escalate to Human Support Agent"
        })