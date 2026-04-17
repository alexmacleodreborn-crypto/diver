# Context Life System MVP
# Run with: streamlit run app.py

import streamlit as st
import datetime
import json
import os

DATA_FILE = "data.json"

# ---------- Storage ----------
def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)


# ---------- UI ----------
st.set_page_config(page_title="Life System", layout="wide")
st.title("🧠 Life System Dashboard")

menu = st.sidebar.selectbox("Menu", ["New Entry", "Timeline", "Filter"])

data = load_data()

# ---------- NEW ENTRY ----------
if menu == "New Entry":
    st.header("Add Entry")

    entry_type = st.selectbox("Type", ["reflection", "medication", "appointment", "symptom"])

    timestamp = st.datetime_input("Time", datetime.datetime.now())

    st.subheader("Context")
    location = st.text_input("Location")
    people = st.text_input("People (comma separated)")

    st.subheader("Body State")
    energy = st.slider("Energy", 0, 10, 5)
    stress = st.slider("Stress", 0, 10, 5)

    content = {}
    medical = {}

    if entry_type == "reflection":
        st.subheader("Reflection")
        content["event"] = st.text_area("What happened?")
        content["thoughts_then"] = st.text_area("What were you thinking?")
        content["feelings_then"] = st.text_input("Feelings (comma separated)")
        content["understanding_now"] = st.text_area("How do you understand it now?")

    elif entry_type == "medication":
        st.subheader("Medication")
        medical["name"] = st.text_input("Medication name")
        medical["dose"] = st.text_input("Dose")

    elif entry_type == "appointment":
        st.subheader("Appointment")
        content["type"] = st.text_input("Type (GP, therapy, etc)")
        content["notes_before"] = st.text_area("Notes before")
        content["notes_after"] = st.text_area("Notes after")

    elif entry_type == "symptom":
        st.subheader("Symptom")
        content["symptom"] = st.text_input("What happened?")
        content["severity"] = st.slider("Severity", 1, 10, 5)

    tags = st.text_input("Tags (comma separated)")

    if st.button("Save Entry"):
        entry = {
            "type": entry_type,
            "timestamp": timestamp.isoformat(),
            "context": {
                "location": location,
                "people": [p.strip() for p in people.split(",") if p]
            },
            "body_state": {
                "energy": energy,
                "stress": stress
            },
            "content": content,
            "medical": medical,
            "tags": [t.strip() for t in tags.split(",") if t]
        }

        data.append(entry)
        save_data(data)
        st.success("Saved!")

# ---------- TIMELINE ----------
elif menu == "Timeline":
    st.header("Timeline")

    sorted_data = sorted(data, key=lambda x: x["timestamp"], reverse=True)

    for entry in sorted_data:
        with st.expander(f"{entry['type']} - {entry['timestamp']}"):
            st.json(entry)

# ---------- FILTER ----------
elif menu == "Filter":
    st.header("Filter Entries")

    type_filter = st.selectbox("Type", ["all", "reflection", "medication", "appointment", "symptom"])
    tag_filter = st.text_input("Tag contains")

    filtered = data

    if type_filter != "all":
        filtered = [e for e in filtered if e["type"] == type_filter]

    if tag_filter:
        filtered = [e for e in filtered if tag_filter in e.get("tags", [])]

    for entry in filtered:
        with st.expander(f"{entry['type']} - {entry['timestamp']}"):
            st.json(entry)
