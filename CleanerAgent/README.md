# 🌟 Lumio - AI-Powered Data Quality & Cleaning Agent

Lumio is an intelligent multi-agent system that automatically analyzes datasets, detects quality issues, cleans messy data, and generates actionable recommendations for users.

Built for the **Mesh API AI Hackathon**.

---

# 🚀 Features

✅ Dataset Scanner Agent
- Detects dataset shape, columns, data types, and missing values.

✅ Data Quality Agent
- Calculates data quality metrics.
- Detects duplicates and inconsistencies.
- Generates quality reports.

✅ Data Cleaning Agent
- Standardizes column names.
- Removes duplicate rows.
- Handles missing values intelligently.
- Cleans text columns.
- Converts date columns.

✅ Recommendation Agent
- Generates AI-powered recommendations using Mesh API.
- Suggests preprocessing steps and next actions.

✅ Streamlit Web Application
- Upload datasets.
- View reports interactively.
- Download cleaned datasets.

---

# 🏗️ Project Architecture

```text
Dataset
   │
   ▼
Scanner Agent
   │
   ▼
Quality Agent
   │
   ▼
Cleaning Agent
   │
   ▼
Recommendation Agent (Mesh API)
   │
   ▼
Final Reports + Cleaned Dataset
```

---

# 📂 Project Structure

```text
Lumio/
│
├── agents/
│   ├── scanner_agent.py
│   ├── quality_agent.py
│   ├── cleaning_agent.py
│   └── recommendation_agent.py
│
├── data/
│   ├── raw/
│   └── cleaned/
│
├── app.py
├── test_cleaning.py
├── test_recommendation.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/lumio.git
cd lumio
```

Create virtual environment:

```bash
python -m venv .venv
```

Activate:

### Windows

```bash
.venv\Scripts\activate
```

### Mac/Linux

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# ▶️ Run the Application

```bash
streamlit run app.py
```

---

# 🧠 Technologies Used

- Python
- Pandas
- NumPy
- Streamlit
- OpenAI SDK
- Mesh API
- dotenv

---

# 🔗 Mesh API Integration

Lumio integrates with **Mesh API** using the OpenAI-compatible SDK.

```python
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("MESH_API_KEY"),
    base_url=os.getenv("MESH_BASE_URL")
)
```

The Recommendation Agent routes AI-powered recommendations through Mesh API.

**Note:** During testing, the account returned an `insufficient balance` error because no free credits were available on the account.

---

# 🎯 Use Cases

- Data preprocessing
- Data science workflows
- Machine learning pipelines
- Dataset quality assessment
- Educational purposes
- Business analytics


# 👨‍💻 Author

**Rudra Pratap**

GitHub:
https://github.com/CodewithRudra10

---

# ⭐ Future Improvements

- Bias Detection Agent
- Automated Feature Engineering
- Advanced Data Profiling
- LLM-powered Insights
- Multi-format Export Support
- Batch Dataset Processing

---

# 📜 License

This project is licensed under the MIT License.