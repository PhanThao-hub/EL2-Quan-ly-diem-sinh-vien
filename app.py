import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quan ly diem sinh vien", layout="wide")
st.title("Quan ly diem sinh vien")

data = {
    "Ho-ten": ["An", "Binh", "Chi", "Dung", "Ha", "Lan", "Minh", "Nam", "Phuc", "Trang"],
    "Chuyen-can": [8, 9, 7, 10, 8, 6, 9, 7, 8, 10],
    "Giua-ki": [7, 8, 6, 9, 7, 5, 8, 6, 7, 9],
    "Cuoi-ki": [8, 9, 7, 8, 9, 6, 8, 7, 8, 10],
}
df = pd.DataFrame(data)
df["Tong_ket"] = (0.2 * df["Chuyen-can"] + 0.3 * df["Giua-ki"] + 0.5 * df["Cuoi-ki"]).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return "Gioi"
    if diem >= 7.0:
        return "Kha"
    if diem >= 5.5:
        return "Trung binh"
    return "Yeu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

st.dataframe(df, use_container_width=True)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Diem TB lop", round(df["Tong_ket"].mean(), 2))
c2.metric("Cao nhat", df["Tong_ket"].max())
c3.metric("Thap nhat", df["Tong_ket"].min())
c4.metric("So SV dat", int((df["Tong_ket"] >= 5.0).sum()))

fig, ax = plt.subplots(figsize=(10, 6))
ax.barh(df["Ho-ten"], df["Tong_ket"], color="blue")
ax.set_title("Diem tong ket cua 10 sinh vien")
ax.set_xlabel("Diem tong ket")
ax.set_ylabel("Ho ten sinh vien")
ax.set_xlim(0, 10)
ax.invert_yaxis()
st.pyplot(fig)
