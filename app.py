
import streamlit as st
from ai import atlas_ai
from database import (
    add_person,
    get_people,
    add_organisation,
    get_organisations,
    add_relationship,
    get_relationships
)

st.set_page_config(page_title="ATLAS", layout="wide")

st.title("ATLAS")
st.subheader("Geospatial Intelligence Platform")

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Navigate",
    [
        "Dashboard",
        "People",
        "Organisations",
        "Relationship Network",
        "Conflict Monitoring",
        "ATLAS AI"
    ]
)

if page == "Dashboard":
    st.write("Welcome to ATLAS.")

    col1, col2, col3 = st.columns(3)

    col1.metric("People", len(get_people()))
    col2.metric("Organisations", len(get_organisations()))
    col3.metric("Relationships", len(get_relationships()))

elif page == "People":
    st.header("People Database")

    with st.form("person_form"):
        name = st.text_input("Name")
        description = st.text_area("Description")
        location = st.text_input("Location")
        source = st.text_input("Information source")

        submitted = st.form_submit_button("Save record")

        if submitted:
            if name.strip() and source.strip():
                add_person(name, description, location, source)
                st.success("Record saved.")
                st.rerun()
            else:
                st.warning("Enter a name and information source.")

    st.subheader("Saved records")

    for person in get_people():
        with st.expander(person[1]):
            st.write("Description:", person[2])
            st.write("Location:", person[3])
            st.write("Source:", person[4])
            st.write("Verification:", person[5])

elif page == "Organisations":
    st.header("Organisations Database")

    with st.form("organisation_form"):
        name = st.text_input("Organisation name")
        description = st.text_area("Description")
        location = st.text_input("Location")
        source = st.text_input("Information source")

        submitted = st.form_submit_button("Save organisation")

        if submitted:
            if name.strip() and source.strip():
                add_organisation(name, description, location, source)
                st.success("Organisation saved.")
                st.rerun()
            else:
                st.warning("Enter an organisation name and source.")

    st.subheader("Saved organisations")

    for organisation in get_organisations():
        with st.expander(organisation[1]):
            st.write("Description:", organisation[2])
            st.write("Location:", organisation[3])
            st.write("Source:", organisation[4])

elif page == "Relationship Network":
    st.header("Relationship Network")

    people = get_people()
    organisations = get_organisations()

    if people and organisations:
        st.subheader("Create a documented connection")

        with st.form("relationship_form"):

            person = st.selectbox(
                "Select person",
                people,
                format_func=lambda p: p[1]
            )

            organisation = st.selectbox(
                "Select organisation",
                organisations,
                format_func=lambda o: o[1]
            )

            relationship = st.text_input(
                "Nature of connection",
                placeholder="Example: Publicly listed employee"
            )

            source = st.text_input(
                "Evidence source",
                placeholder="Example: Official organisation website"
            )

            submitted = st.form_submit_button("Save connection")

            if submitted:
                if relationship.strip() and source.strip():
                    add_relationship(
                        person[0],
                        organisation[0],
                        relationship,
                        source
                    )
                    st.success("Connection saved.")
                    st.rerun()
                else:
                    st.warning("Enter the connection and its source.")

    else:
        st.info(
            "Add at least one person and one organisation "
            "before creating a connection."
        )

    st.divider()
    st.subheader("Recorded connections")

    relationships = get_relationships()

    if relationships:
        for item in relationships:
            with st.expander(f"{item[1]} — {item[2]}"):
                st.write("Connection:", item[3])
                st.write("Evidence source:", item[4])
                st.write("Verification:", item[5])
    else:
        st.info("No connections recorded yet.")

elif page == "Conflict Monitoring":
    st.header("Conflict Monitoring")
    st.info("Public event monitoring coming next.")

elif page == "ATLAS AI":
    st.header("ATLAS AI")

    question = st.text_area("What would you like ATLAS to analyse?")
    information = st.text_area("Information to analyse", height=200)

    if st.button("Analyse"):
        if question.strip():
            with st.spinner("ATLAS AI is analysing..."):
                answer = atlas_ai(question, information)

            st.subheader("Analysis")
            st.write(answer)
        else:
            st.warning("Please enter a question.")
