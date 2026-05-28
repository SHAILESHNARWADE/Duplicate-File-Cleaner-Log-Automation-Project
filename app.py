import streamlit as st
from duplicate import DeleteDuplicate, SendMail

st.title("Duplicate File Remover")

folder = st.text_input("Enter Folder Path")

email = st.text_input("Enter Email")

if st.button("Remove Duplicate Files"):

    result = DeleteDuplicate(folder)

    if isinstance(result, str):
        st.error(result)

    else:

        st.success(f"{len(result)} duplicate files deleted")

        for file in result:
            st.write(file)

        if email:

            mail_result = SendMail(email)

            st.info(mail_result)