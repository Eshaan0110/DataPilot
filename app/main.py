
import pandas as pd
import streamlit as st

from app.services.query_service import answer_question
from app.ui.charts import create_chart

# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="DataPilot",
    page_icon="📊",
    layout="wide",
)

st.title("DataPilot")
st.caption("Your intelligent natural-language data analyst.")


# --------------------------------------------------
# 2. SESSION STATE
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# --------------------------------------------------
# 3. DISPLAY QUERY RESULTS
# --------------------------------------------------

def display_response(response: dict):
    """Display the SQL, explanation and query results."""

    if "error" in response:
        st.error(response["error"])
        return

    st.markdown(response["explanation"])
    st.subheader("AI Insights")

    st.markdown(response["insights"])
    with st.expander("View generated SQL"):
        st.code(response["sql"], language="sql")

    results = response["results"]

    if results:
        st.subheader("Query Results")

        dataframe = pd.DataFrame(results)

        st.dataframe(
            dataframe,
            use_container_width=True,
        )
    else:
        st.info("The query returned no results.")
    # Generate a chart from the query results.
    figure = create_chart(dataframe)

    if figure is not None:
        st.subheader("Visualisation")

        st.plotly_chart(
            figure,
            use_container_width=True,
        )


# --------------------------------------------------
# 4. SIDEBAR
# --------------------------------------------------

with st.sidebar:
    st.title("DataPilot 📊")
    st.caption("AI-powered database analytics")

    st.divider()

    st.subheader("About")
    st.write(
        "Ask questions about your e-commerce database "
        "using natural language."
    )

    if st.button("Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()


# --------------------------------------------------
# 5. DISPLAY CHAT HISTORY
# --------------------------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        if message["role"] == "user":
            st.markdown(message["content"])

        else:
            display_response(message["response"])


# --------------------------------------------------
# 6. HANDLE NEW QUESTIONS
# --------------------------------------------------

question = st.chat_input("Ask DataPilot anything about your data...")


if question:

    # 1. Collect the last few conversation messages.
    recent_messages = st.session_state.messages[-6:]

    history_parts = []

    for message in recent_messages:

        if message["role"] == "user":
            history_parts.append(
                f"User: {message['content']}"
            )

        elif message["role"] == "assistant":
            response = message["response"]

            if "error" not in response:
                previous_insights = response.get(
                    "insights",
                    response.get("explanation", ""),
                )

                history_parts.append(
                    f"DataPilot: {previous_insights[:500]}"
                )

    chat_history = "\n".join(history_parts)

    # 2. Save and display the current question.
    st.session_state.messages.append({
        "role": "user",
        "content": question,
    })

    with st.chat_message("user"):
        st.markdown(question)

    # 3. Process the question with conversation context.
    with st.chat_message("assistant"):

        with st.spinner("Analyzing your data..."):
            response = answer_question(
                question,
                chat_history=chat_history,
            )

        display_response(response)

    # 4. Save the assistant response.
    st.session_state.messages.append({
        "role": "assistant",
        "response": response,
    })
