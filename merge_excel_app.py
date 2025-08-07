# merge_excel_app.py
import streamlit as st
import pandas as pd
import io

st.set_page_config(page_title="Merge Excel Tool", layout="centered")

st.title("🧩 Merge Excel (เลือกไฟล์ + คอลัมน์)")

uploaded_file = st.file_uploader("📁 อัปโหลดไฟล์ Excel ที่มี 2 Sheet", type=["xlsx"])

if uploaded_file:
    try:
        xls = pd.ExcelFile(uploaded_file)
        sheet1 = xls.parse(xls.sheet_names[0])
        sheet2 = xls.parse(xls.sheet_names[1])
        
        st.success("โหลดไฟล์สำเร็จ ✅")
        st.write("Sheet1 Preview:", sheet1.head())
        st.write("Sheet2 Preview:", sheet2.head())

        left_on = st.selectbox("🔗 เลือกคอลัมน์จาก Sheet1 สำหรับ Merge", sheet1.columns)
        right_on = st.selectbox("🔗 เลือกคอลัมน์จาก Sheet2 สำหรับ Merge", sheet2.columns)

        if st.button("Merge Now"):
            merged_df = pd.merge(sheet1, sheet2, how='left', left_on=left_on, right_on=right_on)
            st.success("✅ Merge เสร็จเรียบร้อย")

            # แสดงผล
            st.dataframe(merged_df)

            # Download button
            buffer = io.BytesIO()
            merged_df.to_excel(buffer, index=False)
            buffer.seek(0)
            st.download_button("📥 ดาวน์โหลดไฟล์ Excel ที่รวมแล้ว", data=buffer, file_name="merged_output.xlsx")

    except Exception as e:
        st.error(f"เกิดข้อผิดพลาด: {e}")
