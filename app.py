import streamlit as st
from utils.clause_splitter import split_into_clauses
from utils.risk_detector import detect_risk, contract_summary

st.set_page_config(page_title="Contract Risk Analysis Bot")

st.title("📄 Contract Analysis & Risk Assessment Bot")
st.write("Upload a contract to extract clauses and identify legal risks.")

# File uploader
uploaded_file = st.file_uploader(
    "Upload Contract (.txt only for now)",
    type=["txt"]
)

if uploaded_file is not None:
    # Read file
    contract_text = uploaded_file.read().decode("utf-8")

    # Show original text
    st.subheader("📜 Original Contract Text")
    st.text_area("Contract Content", contract_text, height=200)

    # Split into clauses
    clauses = split_into_clauses(contract_text)

    # Risk analysis section
    st.subheader("⚠️ Clause Risk Analysis")

    high_count = 0
    medium_count = 0
    low_count = 0

    for i, clause in enumerate(clauses, start=1):
        risk, reason = detect_risk(clause)

        if risk == "High":
            st.error(f"Clause {i} – HIGH RISK 🚨")
            high_count += 1
        elif risk == "Medium":
            st.warning(f"Clause {i} – MEDIUM RISK ⚠️")
            medium_count += 1
        else:
            st.success(f"Clause {i} – LOW RISK ✅")
            low_count += 1

        st.write(clause)
        st.write("**Reason:**", reason)
        st.markdown("---")

    # Overall risk summary
    st.subheader("📊 Overall Contract Risk Summary")
    st.write(f"🔴 High Risk Clauses: {high_count}")
    st.write(f"🟡 Medium Risk Clauses: {medium_count}")
    st.write(f"🟢 Low Risk Clauses: {low_count}")

    if high_count > 0:
        st.error("⚠️ Overall Contract Risk: HIGH")
    elif medium_count > 0:
        st.warning("⚠️ Overall Contract Risk: MEDIUM")
    else:
        st.success("✅ Overall Contract Risk: LOW")

    # Simplified contract summary
    st.subheader("📝 Simplified Contract Summary")
    summary_text = contract_summary(high_count, medium_count, low_count)
    st.info(summary_text)
