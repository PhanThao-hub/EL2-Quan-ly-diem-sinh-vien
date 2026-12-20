import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="QUẢN LÝ ĐIỂM SINH VIÊN", layout="wide")

# 1. Tiêu đề
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# Tạo DataFrame
data = {
    "Họ tên": ["An", "Binh", "Chi", "Dung", "Ha", "Lan", "Minh", "Nam", "Phuc", "Trang"],
    "Chuyên cần": [8, 9, 7, 10, 8, 6, 9, 7, 8, 10],
    "Giữa kỳ": [7, 8, 6, 9, 7, 5, 8, 6, 7, 9],
    "Cuối kỳ": [8, 9, 7, 8, 9, 6, 8, 7, 8, 10],
}
df = pd.DataFrame(data)

# Tính điểm tổng kết
df["Tổng kết"] = (
    0.2 * df["Chuyên cần"]
    + 0.3 * df["Giữa kỳ"]
    + 0.5 * df["Cuối kỳ"]
).round(2)

# Xếp loại
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    if diem >= 7.0:
        return "Khá"
    if diem >= 5.5:
        return "Trung bình"
    return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

# 2. Hiển thị bảng điểm 10 sinh viên
st.subheader("Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True)

# 3, 4, 5. Thống kê lớp
diem_tb = df["Tổng kết"].mean()
diem_max = df["Tổng kết"].max()
diem_min = df["Tổng kết"].min()
sv_max = ", ".join(df[df["Tổng kết"] == diem_max]["Họ tên"].tolist())
sv_min = ", ".join(df[df["Tổng kết"] == diem_min]["Họ tên"].tolist())
so_sv_dat = int((df["Tổng kết"] >= 5.0).sum())

st.subheader("Thống kê lớp")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm TB lớp", round(diem_tb, 2))
c2.metric("Điểm cao nhất", f"{diem_max} ({sv_max})")
c3.metric("Điểm thấp nhất", f"{diem_min} ({sv_min})")
c4.metric("Số SV đạt", f"{so_sv_dat}/{len(df)}")

# 6 & 7. Selectbox chọn sinh viên và hiển thị chi tiết
st.subheader("Tra cứu điểm từng sinh viên")
selected_sv = st.selectbox("Chọn một sinh viên:", df["Họ tên"])
sv_info = df[df["Họ tên"] == selected_sv].iloc[0]

col_a, col_b, col_c, col_d, col_e = st.columns(5)
col_a.metric("Chuyên cần", sv_info["Chuyên cần"])
col_b.metric("Giữa kỳ", sv_info["Giữa kỳ"])
col_c.metric("Cuối kỳ", sv_info["Cuối kỳ"])
col_d.metric("Tổng kết", sv_info["Tổng kết"])
col_e.metric("Xếp loại", sv_info["Xếp loại"])

# 8. Biểu đồ cột điểm tổng kết của 10 sinh viên
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(df["Họ tên"], df["Tổng kết"], color="steelblue")
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Họ tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
st.pyplot(fig)

# 9. Họ tên và MSSV ở cuối trang (chữ nhỏ)
st.divider()
st.caption("Người thực hiện: Phan Thanh Thảo | MSSV: [ĐIỀN_MSSV_CỦA_BẠN]")
