import streamlit as st
st.title("Column Layout in streamlit")
col1, col2, col3 = st.columns(3)
with col1:
    st.header("Column 1")
    st.write("This is the first column.")
with col2:
    st.header("Column 2")
    st.write("This is the second column.")
with col3:
    st.header("Column 3")
    st.write("This is the third column.")
import streamlit as st
st.title("Expanding Columns in Streamlit")
with st.container():
    st.subheader("container 1")
    st.write("This is the first container.")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.subheader("Column 1")
        st.write("This is the first column.")
    with col2:
        st.subheader("Column 2")
        st.write("This is the second column.")
    with col3:
        st.subheader("Column 3")
        st.write("This is the third column.")
with st.container():
    st.subheader("container 2")
    st.write("This is the second container.")
with st.container():
    st.subheader("container 3")
    st.write("This is the third container.")
st.title("Expander layout in Streamlit")
with st.expander("Expander 1"):
    st.subheader("Expander 1")
    st.write("This is the first expander.")
with st.expander("Expander 2"):
    st.subheader("Expander 2")
    st.write("This is the second expander.")
with st.expander("Expander 3"):
    st.subheader("Expander 3")
    st.write("This is the third expander.")
st.title("Tabs layout in Streamlit")
tab1, tab2, tab3 = st.tabs(["Tab 1", "Tab 2", "Tab 3"])
with tab1:
    st.subheader("Tab 1")
    st.write("This is the first tab.")
with tab2:
    st.subheader("Tab 2")
    st.write("This is the second tab.")
with tab3:
    st.subheader("Tab 3")
    st.write("This is the third tab.")