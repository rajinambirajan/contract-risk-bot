📄 Contract Analysis & Risk Assessment Bot
🏆 GUVI–HCL Career Carnival Hackathon 2026

Category: Data Science / GenAI
Mode: Individual Project

📌 Project Overview

Small and medium business owners often struggle to understand complex legal contracts and identify risky clauses before signing.
This project is a GenAI-inspired Contract Analysis & Risk Assessment Bot that helps users analyze contracts in simple business language, identify potential legal risks, and get a clear risk summary without requiring legal expertise.

The system breaks contracts into clauses, evaluates risk levels, and provides plain-language explanations to support informed decision-making.

⚠️ This tool is for educational and preliminary analysis purposes only and does not replace professional legal advice.

🎯 Key Features

📂 Upload contract files (TXT format – MVP)

✂️ Automatic clause extraction

⚠️ Clause-level risk detection (Low / Medium / High)

🧠 Explainable risk reasoning in simple English

📊 Overall contract risk summary

🧾 SME-friendly executive summary

🖥️ Interactive web UI built using Streamlit

🛠️ Technology Stack

Programming Language: Python

UI Framework: Streamlit

NLP Techniques:

Text preprocessing

Rule-based clause classification

Architecture: Modular Python files

Deployment: Streamlit-compatible cloud platforms

⚙️ How the System Works

User uploads a contract file

The system extracts and preprocesses the text

Contract is split into individual clauses

Each clause is analyzed using rule-based NLP logic

Risk level is assigned (Low / Medium / High)

A plain-language explanation is generated

Overall contract risk and summary are displayed

🧪 Sample Risk Categories

Unilateral termination clauses

Broad indemnity obligations

Jurisdiction-related risks

Standard payment clauses

📊 Output Example

🔴 High Risk Clauses: 2

🟡 Medium Risk Clauses: 1

🟢 Low Risk Clauses: 1

Overall Contract Risk: HIGH

▶️ How to Run the Project Locally
1️⃣ Install dependencies
pip install streamlit

2️⃣ Run the application
streamlit run app.py

3️⃣ Upload a .txt contract file and view analysis
📁 Project Structure
contract-risk-bot/
│
├── app.py
├── requirements.txt
├── README.md
│
├── utils/
│   ├── clause_splitter.py
│   ├── risk_detector.py
│
└── sample_contracts/
    └── sample.txt

🔒 Confidentiality & Ethics

No external legal databases or APIs used

All analysis is done locally

Designed for educational and preliminary review purposes

🚀 Future Enhancements

PDF & DOC file support

AI-based clause rewriting suggestions

Hindi contract analysis support

PDF export of analysis reports

👩‍💻 Author

Raji N
GUVI–HCL Career Carnival Hackathon 2026 Participant

🏁 Conclusion

This project demonstrates the practical application of Data Science, NLP, and GenAI concepts to solve a real-world business problem. It empowers SMEs by improving contract transparency and reducing first-level legal uncertainty.