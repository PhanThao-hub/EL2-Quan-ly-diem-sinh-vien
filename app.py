import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
#1 Tao DataFrame
import pandas as pd
data = {
"Ho-ten": ["An", "Binh", "Chi", "Dung", "Ha", "Lan", "Minh", "Nam", "Phuc", "Trang"],
"Chuyen-can": [8, 9, 7, 10, 8, 6, 9, 7, 8, 10],
"Giua-ki": [7, 8, 6, 9, 7, 5, 8, 6, 7, 9],
"Cuoi-ki": [8, 9, 7, 8, 9, 6, 8, 7, 8, 10]
}
df = pd.DataFrame(data)
print(df)

 #2 Tinh diem tong ket
df["Tong_ket"] = (
    0.2 * df["Chuyen-can"]
    + 0.3 * df["Giua-ki"]
    + 0.5 * df["Cuoi-ki"]
)
print(df)

#3 Xep loai sinh vien
def xep_loai(diem):
  if diem>=8.5:
    return("Gioi")
  elif diem>=7.0:
    return("Kha")
  elif diem>=5.5:
    return("Trung binh")
  else:
    return("Yeu")

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)
print(df)

#4 Thong ke
diem_tb = df["Tong_ket"].mean()
sv_cao_nhat = df["Tong_ket"].max()
sv_thap_nhat = df["Tong_ket"].min()
so_sv_dat = (df["Tong_ket"] >=5.0).sum()
print("Diem trung binh lop:", round(diem_tb, 2))

print("Sinh vien cao nhat:")
print(sv_cao_nhat)

print("Sinh vien thap nhat:")
print(sv_thap_nhat)

print("So sinh vien dat:", so_sv_dat)

#5 Truc quan hoa
import matplotlib.pyplot as plt

plt.figure(figsize=(10,6))

plt.barh(df["Ho-ten"], df["Tong_ket"], color="blue")
plt.title("Diem tong ket cua 10 sinh vien")
plt.xlabel("Diem tong ket")
plt.ylabel("Ho ten sinh vien")

plt.xlim(0, 10)
plt.show()


