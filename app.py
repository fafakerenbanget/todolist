import streamlit as st
from datetime import datetime

st.set_page_config(page_title="To-Do List", page_icon="✅", layout="centered")

# ---------- Inisialisasi state ----------
if "tasks" not in st.session_state:
    st.session_state.tasks = []  # setiap task: {"text": str, "done": bool, "created": str}

st.title("✅ To-Do List App")
st.caption("Aplikasi daftar tugas sederhana dengan Streamlit")

# ---------- Form tambah tugas ----------
with st.form("add_task_form", clear_on_submit=True):
    col1, col2 = st.columns([4, 1])
    with col1:
        new_task = st.text_input("Tugas baru", placeholder="Tulis tugas di sini...", label_visibility="collapsed")
    with col2:
        submitted = st.form_submit_button("Tambah", use_container_width=True)

    if submitted and new_task.strip():
        st.session_state.tasks.append({
            "text": new_task.strip(),
            "done": False,
            "created": datetime.now().strftime("%d %b %Y, %H:%M")
        })

st.divider()

# ---------- Filter ----------
filter_option = st.radio(
    "Tampilkan:",
    ["Semua", "Belum selesai", "Selesai"],
    horizontal=True
)

tasks = st.session_state.tasks

if filter_option == "Belum selesai":
    display_tasks = [t for t in tasks if not t["done"]]
elif filter_option == "Selesai":
    display_tasks = [t for t in tasks if t["done"]]
else:
    display_tasks = tasks

# ---------- Statistik ----------
total = len(tasks)
done_count = sum(1 for t in tasks if t["done"])
if total > 0:
    st.progress(done_count / total, text=f"{done_count}/{total} tugas selesai")

# ---------- Daftar tugas ----------
if not display_tasks:
    st.info("Tidak ada tugas untuk ditampilkan.")
else:
    for idx, task in enumerate(tasks):
        if task not in display_tasks:
            continue

        col1, col2, col3 = st.columns([0.5, 4, 0.7])

        with col1:
            checked = st.checkbox("", value=task["done"], key=f"check_{idx}")
            if checked != task["done"]:
                st.session_state.tasks[idx]["done"] = checked
                st.rerun()

        with col2:
            if task["done"]:
                st.markdown(f"~~{task['text']}~~  \n:gray[Dibuat: {task['created']}]")
            else:
                st.markdown(f"**{task['text']}**  \n:gray[Dibuat: {task['created']}]")

        with col3:
            if st.button("🗑️", key=f"delete_{idx}"):
                st.session_state.tasks.pop(idx)
                st.rerun()

st.divider()

# ---------- Tombol hapus semua yang selesai ----------
if done_count > 0:
    if st.button("Hapus semua tugas yang sudah selesai"):
        st.session_state.tasks = [t for t in st.session_state.tasks if not t["done"]]
        st.rerun()

st.caption("Dibuat dengan ❤️ menggunakan Streamlit")