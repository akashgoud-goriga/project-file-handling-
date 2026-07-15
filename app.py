import os
from pathlib import Path
import streamlit as st

# ---------------------- PAGE CONFIGURATION ----------------------
st.set_page_config(
    page_title="File Manager Studio -AKASH GORIGA",
    page_icon="🗂️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------- CUSTOM CSS STYLING ----------------------
st.markdown("""
    <style>
    .main-header {
        font-size: 2.2rem;
        font-weight: 700;
        color: #1E3A8A;
        margin-bottom: -5px;
    }
    .sub-header {
        font-size: 1rem;
        color: #64748B;
        margin-bottom: 1.5rem;
    }
    .stButton>button {
        width: 100%;
        border-radius: 6px;
        font-weight: 600;
        transition: all 0.2s ease;
    }
    .stButton>button:hover {
        transform: translateY(-1px);
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
    }
    </style>
""", unsafe_allow_html=True)

# ---------------------- HEADER SECTION ----------------------
st.markdown('<div class="main-header">🗂️ File Manager Studio</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">A modern, intuitive GUI for local file CRUD operations</div>', unsafe_allow_html=True)

# ---------------------- SIDEBAR: LIVE FILE EXPLORER ----------------------
with st.sidebar:
    st.header("📂 Current Directory")
    st.caption(f"Path: `{Path.cwd()}`")
    
    # Dynamically scan and list local files in the working directory
    files = [f.name for f in Path.cwd().iterdir() if f.is_file() and not f.name.startswith(".")]
    
    if files:
        st.write("**Available Files:**")
        for f in sorted(files):
            st.code(f, language="text")
    else:
        st.info("No files found in the current directory.")
        
    st.divider()
    st.markdown("### 💡 Quick Tips")
    st.markdown("- **Create:** Add new `.txt`, `.md`, or `.py` files.\n- **Read/Update:** Use the dropdowns to select from currently available files instead of typing names manually.")

# ---------------------- WORKSPACE TABS ----------------------
tab_create, tab_read, tab_update, tab_delete = st.tabs([
    "✨ Create File", 
    "📖 Read File", 
    "✏️ Update File", 
    "🗑️ Delete File"
])

# --- 1. CREATE FILE ---
with tab_create:
    st.subheader("Create a New File")
    with st.container(border=True):
        create_name = st.text_input("File Name (with extension)", placeholder="e.g., notes.txt", key="create_name")
        create_data = st.text_area("Initial Content", placeholder="Type anything to add to the file...", height=150, key="create_data")
        
        if st.button("Create File", type="primary", key="btn_create"):
            if not create_name.strip():
                st.warning("Please enter a valid file name.")
            else:
                try:
                    path = Path(create_name.strip())
                    if not path.exists():
                        with open(path, "w") as f:
                            f.write(create_data)
                        st.success(f"File **{path}** created successfully!")
                        st.rerun()  # Refresh sidebar file list instantly
                    else:
                        st.error("The file already exists. Switch to the Update tab to modify it.")
                except Exception as err:
                    st.error(f"An error occurred: {err}")

# --- 2. READ FILE ---
with tab_read:
    st.subheader("Read Existing File")
    with st.container(border=True):
        read_name = st.selectbox("Select a file to read", options=[""] + sorted(files), key="read_name")
        
        if st.button("Read Content", type="primary", key="btn_read"):
            if not read_name:
                st.warning("Please select a file from the dropdown.")
            else:
                try:
                    path = Path(read_name)
                    if path.exists():
                        with open(path, "r") as f:
                            content = f.read()
                        st.success(f"Successfully loaded **{path}**")
                        st.text_area("File Content Preview", value=content, height=250, disabled=True)
                    else:
                        st.error(f"No file named **{path}** exists.")
                except Exception as err:
                    st.error(f"An error occurred: {err}")

# --- 3. UPDATE FILE ---
with tab_update:
    st.subheader("Update Existing File")
    with st.container(border=True):
        update_name = st.selectbox("Select a file to update", options=[""] + sorted(files), key="update_name")
        action = st.radio("Choose Action", options=["Rename File", "Append Content", "Overwrite Content"], horizontal=True)
        
        st.divider()
        
        if action == "Rename File":
            new_name = st.text_input("New File Name", placeholder="e.g., renamed_notes.txt")
            if st.button("Rename", type="primary", key="btn_rename"):
                if not update_name or not new_name.strip():
                    st.warning("Please select an existing file and enter a new name.")
                else:
                    try:
                        path = Path(update_name)
                        new_path = Path(new_name.strip())
                        if path.exists():
                            if not new_path.exists():
                                path.rename(new_path)
                                st.success(f"Renamed **{update_name}** to **{new_name}**!")
                                st.rerun()
                            else:
                                st.error("A file with the new name already exists.")
                        else:
                            st.error("Target file does not exist.")
                    except Exception as err:
                        st.error(f"An error occurred: {err}")
                        
        elif action == "Append Content":
            append_data = st.text_area("Text to Append", placeholder="This text will be added to the end of the file...", height=150)
            if st.button("Append Content", type="primary", key="btn_append"):
                if not update_name:
                    st.warning("Please select a file to update.")
                else:
                    try:
                        path = Path(update_name)
                        if path.exists():
                            with open(path, "a") as f:
                                f.write("\n" + append_data)
                            st.success(f"Content appended to **{update_name}** successfully!")
                        else:
                            st.error("Target file does not exist.")
                    except Exception as err:
                        st.error(f"An error occurred: {err}")
                        
        elif action == "Overwrite Content":
            overwrite_data = st.text_area("New Content (Overwrites everything)", placeholder="This text will replace all existing content...", height=150)
            if st.button("Overwrite Content", type="primary", key="btn_overwrite"):
                if not update_name:
                    st.warning("Please select a file to update.")
                else:
                    try:
                        path = Path(update_name)
                        if path.exists():
                            with open(path, "w") as f:
                                f.write(overwrite_data)
                            st.success(f"**{update_name}** was overwritten successfully!")
                        else:
                            st.error("Target file does not exist.")
                    except Exception as err:
                        st.error(f"An error occurred: {err}")

# --- 4. DELETE FILE ---
with tab_delete:
    st.subheader("Delete File")
    with st.container(border=True):
        delete_name = st.selectbox("Select a file to delete", options=[""] + sorted(files), key="delete_name")
        confirm_delete = st.checkbox("I understand that this action is permanent and cannot be undone.")
        
        if st.button("Delete File", type="primary", key="btn_delete"):
            if not delete_name:
                st.warning("Please select a file to delete.")
            elif not confirm_delete:
                st.warning("Please check the confirmation box before deleting.")
            else:
                try:
                    path = Path(delete_name)
                    if path.exists():
                        path.unlink()
                        st.success(f"File **{delete_name}** deleted successfully!")
                        st.rerun()
                    else:
                        st.error(f"No file named **{delete_name}** exists.")
                except Exception as err:
                    st.error(f"An error occurred: {err}")