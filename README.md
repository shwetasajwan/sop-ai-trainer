# 📋 SOP → AI Training System

An AI-powered system that converts any Standard Operating Procedure (SOP) document into structured training material instantly.

Built for **Nutrabay AI Internship Assessment** by Shweta Sajwan.

# 🎯 Problem Statement
Training employees using SOP documents is manual and time-consuming. HR teams spend hours converting dense SOPs into digestible training content, quizzes, and onboarding material — with no consistency or scalability.

## ✅ Solution
A fully automated pipeline that takes any SOP (PDF or TXT) and instantly generates:
- 📌 **Structured Summary** — 5-7 key takeaways with bold keywords
- 🪜 **Step-by-Step Training Content** — digestible training steps with reasoning
- ❓ **Quiz Questions** — 5 evaluation questions with options and correct answers
- 💡 **SOP Improvement Suggestions** — strengths, gaps, and recommendations

## 🔄 Automation Pipeline
This system is **fully automated** — zero manual steps required:
```
User uploads SOP (PDF/TXT)
        ↓
PyPDF2 automatically extracts raw text
        ↓
Text sent to Groq LLaMA 3.3 70B with structured prompt
        ↓
AI automatically generates 4 sections based on difficulty level
        ↓
Streamlit automatically parses and displays in 4 tabs
        ↓
User downloads full report in one click
```

No copy-pasting. No manual formatting. No human effort in between.


## 🚀 Features
- 🎯 **Difficulty Selector** — Beginner / Intermediate / Expert level
- 📊 **SOP Stats** — word count, character count, estimated pages
- 📄 **PDF & TXT Support** — works with any SOP format
- ⬇️ **Downloadable Report** — full training content as .txt file
- 🔄 **Fully Automated Pipeline** — upload → extract → generate → download

## 📸 Screenshots
### Home Screen
<img width="1878" height="824" alt="image" src="https://github.com/user-attachments/assets/b4059ed9-9bf1-4ff4-8b92-f63a2ae8f643" />
### Generated Summary
<img width="1819" height="806" alt="image" src="https://github.com/user-attachments/assets/c42c39bb-6395-4d0b-a878-01033a8e3fbc" />
<img width="1486" height="701" alt="image" src="https://github.com/user-attachments/assets/0b192be4-507b-479d-8d4c-268fa71dc160" />
### Training Steps
<img width="1429" height="827" alt="image" src="https://github.com/user-attachments/assets/babbb79d-6941-4a4b-8069-5a577eea24b4" />
### Quiz Questions
<img width="1481" height="733" alt="image" src="https://github.com/user-attachments/assets/d9579ef3-e1a5-481f-902f-991e8cd95484" />
### SOP Improvements
<img width="1384" height="746" alt="image" src="https://github.com/user-attachments/assets/9ca7fde9-499a-401d-a184-58dce1e5cdbf" />
<img width="1477" height="285" alt="image" src="https://github.com/user-attachments/assets/31a69290-a512-4d8a-b3fe-67bf313f0026" />

## 💡 How It Works
```
User uploads SOP (PDF/TXT)
        ↓
PyPDF2 extracts raw text
        ↓
Text sent to Groq LLaMA 3.3 70B with structured prompt
        ↓
AI generates 4 sections based on difficulty level
        ↓
Streamlit parses and displays in 4 tabs
        ↓
User downloads full report
```
## 🛠️ Tech Stack

| Tool | Version | Purpose |
|---|---|---|
| Python | 3.10+ | Core language |
| Streamlit | Latest | Frontend UI |
| Groq API | LLaMA 3.3 70B | AI text generation |
| PyPDF2 | Latest | PDF text extraction |
| python-dotenv | Latest | Environment variable management |

## Future Improvements
- Export training content as PowerPoint slides
- Multi-language SOP support
- Email generated report directly to team
- Track quiz scores and employee progress

**Your `requirements.txt`:**
```
streamlit
groq
PyPDF2
python-dotenv
```
## 🛠️ Setup Instructions

```bash
# Clone repository
git clone https://github.com/shwetasajwan/sop-ai-trainer.git

# Navigate to folder
cd sop-ai-trainer

# Install dependencies
pip install -r requirements.txt

# Create .env file and add your API key
GROQ_API_KEY=your_api_key_here

# Run the app
streamlit run app.py



