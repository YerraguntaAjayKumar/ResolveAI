import streamlit as st

from frontend import api_client as api

st.set_page_config(
    page_title="ResolveAI",
    page_icon="AI",
    layout="wide"
)


# SESSION INITIALIZATION

defaults = {
    "token": None,
    "profile": None,
    "messages": []
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# LOGOUT

def logout():
    st.session_state.token = None
    st.session_state.profile = None
    st.session_state.messages = []
    st.rerun()


# CENTRALIZED ERROR HANDLING

def handle_error(error):

    if error.status_code == 401:
        st.session_state.token = None
        st.session_state.profile = None
        st.session_state.messages = []
        st.session_state.notice = (
            "Session expired. Please log in again."
        )
        st.rerun()

    elif error.status_code == 403:
        st.error("You do not have permission.")

    else:
        st.error(str(error))


# AUTHENTICATION PAGE

def authentication_page():

    st.title("ResolveAI")
    st.caption("Enterprise Knowledge Assistant")

    if "notice" in st.session_state:
        st.warning(st.session_state.pop("notice"))

    login_tab, register_tab = st.tabs(
        ["Login", "Register"]
    )

    with login_tab:

        with st.form("login_form"):

            username = st.text_input("Username")

            password = st.text_input(
                "Password",
                type="password"
            )

            submitted = st.form_submit_button(
                "Login"
            )

        if submitted:

            try:
                result = api.login(
                    username, password
                )

                token = result["access_token"]
                profile = api.get_profile(token)

                st.session_state.token = token
                st.session_state.profile = profile
                st.session_state.messages = []

                st.rerun()

            except api.APIError as error:
                st.error(str(error))

    with register_tab:

        with st.form("register_form"):

            new_username = st.text_input(
                "Create username"
            )

            new_password = st.text_input(
                "Create password",
                type="password"
            )

            confirm_password = st.text_input(
                "Confirm password",
                type="password"
            )

            submitted = st.form_submit_button(
                "Register"
            )

        if submitted:

            if new_password != confirm_password:
                st.error("Passwords do not match.")

            else:

                try:
                    api.register(
                        new_username,
                        new_password
                    )

                    st.success(
                        "Registration successful. "
                        "Please log in."
                    )

                except api.APIError as error:
                    st.error(str(error))


# CHAT MESSAGE DISPLAY

def display_message(message):

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        sources = message.get("sources", [])

        if sources:

            with st.expander("Source references"):

                for source in sources:
                    st.write(source)


# RAG CHAT PAGE

def chat_page():

    st.header("AI Knowledge Assistant")

    st.caption(
        "Ask questions based on enterprise documents."
    )

    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()

    for message in st.session_state.messages:
        display_message(message)

    question = st.chat_input(
        "Ask an IT-related question...",
        max_chars=500
    )

    if question:

        user_message = {
            "role": "user",
            "content": question
        }

        st.session_state.messages.append(
            user_message
        )

        display_message(user_message)

        try:

            with st.spinner(
                "Searching documents and generating answer..."
            ):

                result = api.ask_question(
                    question,
                    st.session_state.token
                )

            assistant_message = {
                "role": "assistant",
                "content": result["answer"],
                "sources": result["sources"]
            }

            st.session_state.messages.append(
                assistant_message
            )

            display_message(assistant_message)

        except api.APIError as error:
            handle_error(error)


# KNOWLEDGE BASE PAGE

def knowledge_page():

    st.header("Knowledge Base")

    token = st.session_state.token
    role = st.session_state.profile["role"]

    try:

        result = api.get_documents(token)
        documents = result["documents"]

        st.metric(
            "Indexed documents",
            len(documents)
        )

        for document in documents:
            st.write(document)

        if not documents:
            st.info("No documents available.")

    except api.APIError as error:
        handle_error(error)
        return

    if role != "admin":
        st.info(
            "Only administrators can modify documents."
        )
        return

    st.divider()
    st.subheader("Upload document")

    uploaded = st.file_uploader(
        "Choose PDF or TXT",
        type=["pdf", "txt"]
    )

    if uploaded and st.button("Index document"):

        content = uploaded.getvalue()

        if len(content) > 5 * 1024 * 1024:
            st.error("Maximum file size is 5 MB.")

        else:

            try:

                with st.spinner("Indexing document..."):

                    result = api.upload_document(
                        uploaded.name,
                        content,
                        token
                    )

                st.success(
                    f"Indexed {result['chunks']} chunks."
                )

                st.rerun()

            except api.APIError as error:
                handle_error(error)

    st.divider()
    st.subheader("Delete document")

    if documents:

        selected = st.selectbox(
            "Select document",
            documents
        )

        confirmed = st.checkbox(
            "Confirm document deletion"
        )

        if st.button(
            "Delete document",
            disabled=not confirmed
        ):

            try:
                api.delete_document(
                    selected, token
                )

                st.rerun()

            except api.APIError as error:
                handle_error(error)


# SERVICE HEALTH PAGE

def health_page():

    st.header("Microservice Health")

    results = api.check_health()

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Authentication Service")

        if results["auth"]["status"] == "healthy":
            st.success("Running - Port 8001")
        else:
            st.error("Service unavailable")

    with col2:

        st.subheader("RAG Service")

        if results["rag"]["status"] == "healthy":
            st.success("Running - Port 8002")
        else:
            st.error("Service unavailable")

    if st.button("Refresh status"):
        st.rerun()


# MAIN APPLICATION

if not st.session_state.token:

    authentication_page()
    st.stop()


profile = st.session_state.profile

st.sidebar.title("ResolveAI")

st.sidebar.write(
    f"Welcome, {profile['username']}"
)

st.sidebar.caption(
    f"Role: {profile['role']}"
)

page = st.sidebar.radio(
    "Navigation",
    [
        "AI Assistant",
        "Knowledge Base",
        "Service Health"
    ]
)

if st.sidebar.button("Logout"):
    logout()

if page == "AI Assistant":
    chat_page()

elif page == "Knowledge Base":
    knowledge_page()

elif page == "Service Health":
    health_page()
