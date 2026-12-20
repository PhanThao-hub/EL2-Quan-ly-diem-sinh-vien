import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")
st.title("Quản lý điểm sinh viên")
# 1. Tạo DataFrame
data = {
    "Ho-ten": ["An", "Binh", "Chi", "Dung", "Ha", "Lan", "Minh", "Nam", "Phuc", "Trang"],
    "Chuyen-can": [8, 9, 7, 10, 8, 6, 9, 7, 8, 10],
    "Giua-ki": [7, 8, 6, 9, 7, 5, 8, 6, 7, 9],
    "Cuoi-ki": [8, 9, 7, 8, 9, 6, 8, 7, 8, 10],
}
df = pd.DataFrame(data)

# 2. Tính điểm tổng kết
df["Tong_ket"] = (
    0.2 * df["Chuyen-can"]
    + 0.3 * df["Giua-ki"]
    + 0.5 * df["Cuoi-ki"]
).round(2)

# 3. Xếp loại sinh viên
def xep_loai(diem):
    if diem >= 8.5:
        return "Gioi"
    elif diem >= 7.0:
        return "Kha"
    elif diem >= 5.5:
        return "Trung binh"
    else:
        return "Yeu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# Hiển thị bảng dữ liệu
st.subheader("Bảng điểm và xếp loại")
st.dataframe(df, use_container_width=True)

# 4. Thống kê
diem_tb = df["Tong_ket"].mean()
sv_cao_nhat = df["Tong_ket"].max()
sv_thap_nhat = df["Tong_ket"].min()
so_sv_dat = (df["Tong_ket"] >= 5.0).sum()

st.subheader("Thống kê lớp")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Điểm trung bình lớp", round(diem_tb, 2))
col2.metric("Điểm cao nhất", sv_cao_nhat)
col3.metric("Điểm thấp nhất", sv_thap_nhat)
col4.metric("Số sinh viên đạt (>= 5.0)", f"{so_sv_dat}/{len(df)}")

# 5. Trực quan hóa
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 6))
ax.barh(df["Ho-ten"], df["Tong_ket"], color="blue")
ax.set_title("Diem tong ket cua 10 sinh vien")
ax.set_xlabel("Diem tong ket")
ax.set_ylabel("Ho ten sinh vien")
ax.set_xlim(0, 10)
ax.invert_yaxis()  # Hiển thị An ở trên cùng

st.pyplot(fig)

 
