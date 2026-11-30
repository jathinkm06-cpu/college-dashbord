from io import BytesIO
from PIL import Image
import streamlit as st

def show_image_upload():
    st.header("🖼️ Image Upload Dashboard")
    st.write("Upload one or more JPG, JPEG, or PNG images to view them in a gallery.")

    uploaded_files = st.file_uploader(
        "Choose image files",
        type=["jpg", "jpeg", "png"],
        accept_multiple_files=True,
    )

    if not uploaded_files:
        st.info("Choose images above to display the gallery.")
        return

    st.subheader("Image Gallery")
    columns_per_row = 3
    for start in range(0, len(uploaded_files), columns_per_row):
        cols = st.columns(columns_per_row)
        for col, uploaded in zip(cols, uploaded_files[start:start + columns_per_row]):
            try:
                image = Image.open(BytesIO(uploaded.getvalue()))
                with col:
                    st.image(image, caption=uploaded.name, use_container_width=True)
                    st.write(f"**Dimensions:** {image.width} × {image.height} pixels")
                    st.write(f"**File size:** {len(uploaded.getvalue()) / 1024:.2f} KB")
            except Exception:
                with col:
                    st.error(f"Could not display {uploaded.name}.")
