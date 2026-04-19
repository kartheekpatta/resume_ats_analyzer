# 🚀 ATS Resume Analyzer

An intelligent **ATS (Applicant Tracking System) Resume Analyzer** that evaluates how well a resume matches a job description using **NLP + Machine Learning + Semantic Similarity**.

---

## 🔥 Features

* 📄 Upload Resume (PDF)
* 🧠 Semantic similarity using Sentence Transformers
* 🎯 Skill extraction (static + dynamic using NLP)
* ⚡ Intelligent skill matching (semantic + weighted)
* 📊 ATS Score calculation
* 💡 Detailed feedback & improvement suggestions
* 🟢 Matched vs 🔴 Missing skills visualization

---

## 🧠 Tech Stack

* **Frontend:** Streamlit
* **Backend:** Python
* **NLP:** spaCy
* **ML:** scikit-learn
* **Semantic Matching:** Sentence Transformers (BERT)
* **PDF Processing:** PyPDF2

---

## 📁 Project Structure

```
resume-ats-analyzer/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── skills.py
│   └── synonyms.py
│
├── src/
│   ├── extractor.py
│   ├── preprocessing.py
│   ├── skill_extractor.py
│   ├── matcher.py
│   ├── similarity.py
│   ├── ats_score.py
│   ├── explain.py
│   └── model_loader.py
│
├── sample/
│   ├── sample_resume.pdf
│   └── sample_job.txt
│
└── assets/
    └── demo.png
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/resume-ats-analyzer.git
cd resume-ats-analyzer
```

---

### 2️⃣ Create virtual environment

```bash
python -m venv .venv
```

Activate:

**Windows**

```bash
.venv\Scripts\activate
```

**Mac/Linux**

```bash
source .venv/bin/activate
```

---

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Install spaCy model

```bash
python -m spacy download en_core_web_sm
```

---

### 5️⃣ Pre-download ML model (IMPORTANT)

```bash
python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('all-MiniLM-L6-v2')"
```

---

### 6️⃣ Run the app

```bash
python -m streamlit run app.py
```

---

## 🚀 How It Works

1. 📄 Extract text from resume PDF
2. 🧹 Preprocess text
3. 🧠 Extract skills (rule-based + NLP noun phrases)
4. 🎯 Match skills using semantic similarity
5. 🔍 Compute contextual similarity (BERT embeddings)
6. 📊 Calculate ATS score
7. 💡 Generate feedback and suggestions

---

## 📊 Scoring Logic

The ATS score is calculated using:

```
Final Score = (Skill Match + Semantic Similarity) / 2
```

* Skill Match → weighted based on importance
* Semantic Score → contextual understanding using BERT

---

## 💡 Example Output

* 🎯 Skill Match: 65%
* 🧠 Semantic Match: 72%
* 🔥 ATS Score: 68%

✔️ Matched Skills: Python, Machine Learning
❌ Missing Skills: TensorFlow, Docker

---

## ⚡ Performance Optimizations

* Model caching using Streamlit (`@st.cache_resource`)
* Precomputed embeddings (avoids repeated encoding)
* Disabled Streamlit file watcher for faster startup

---

## 🛠️ Future Improvements

* 📊 Visual charts (skill gap graph)
* 🌐 Deploy on Streamlit Cloud
* 🤖 Resume rewriting suggestions (LLM-based)
* 📁 Support for DOCX resumes
* 🎯 Job-role-based scoring system

---

## 🤝 Contributing

Feel free to fork the repo and improve it!

---

## 📌 Author

**Kartheek**

---

## ⭐ If you like this project

Give it a star ⭐ on GitHub!
