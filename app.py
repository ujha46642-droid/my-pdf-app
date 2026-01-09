import streamlit as st
import img2pdf
from PyPDF2 import PdfMerger
import io

st.set_page_config(page_title="PDF Multi-Tool", layout="centered")

st.title("📂 PDF Multi-Tool")
st.write("Convert images to PDF or merge multiple PDFs into one.")

tab1, tab2 = st.tabs(["🖼️ Images to PDF", "📑 Merge PDFs"])

# --- TAB 1: IMAGES TO PDF ---
with tab1:
    st.header("Convert Images")
    uploaded_images = st.file_uploader("Upload Images", type=["jpg", "jpeg", "png"], accept_multiple_files=True)
    
    if uploaded_images:
        st.success(f"{len(uploaded_images)} images uploaded.")
        if st.button("Generate PDF from Images"):
            # Convert images to bytes
            img_bytes_list = [img.read() for img in uploaded_images]
            pdf_data = img2pdf.convert(img_bytes_list)
            
            st.download_button(
                label="📥 Download Image PDF",
                data=pdf_data,
                file_name="images_converted.pdf",
                mime="application/pdf"
            )

# --- TAB 2: MERGE PDFs ---
with tab2:
    st.header("Merge PDF Files")
    uploaded_pdfs = st.file_uploader("Upload PDF files", type=["pdf"], accept_multiple_files=True)
    
    if uploaded_pdfs:
        st.success(f"{len(uploaded_pdfs)} PDFs uploaded.")
        if st.button("Merge All PDFs"):
            merger = PdfMerger()
            for pdf in uploaded_pdfs:
                merger.append(pdf)
            
            # Save merged PDF to a buffer
            output_buffer = io.BytesIO()
            merger.write(output_buffer)
            merger.close()
            
            st.download_button(
                label="📥 Download Merged PDF",
                data=output_buffer.getvalue(),
                file_name="merged_files.pdf",
                mime="application/pdf"
            )
