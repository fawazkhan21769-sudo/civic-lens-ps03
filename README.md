# 🛡️ Civic Lens - Public Disinformation Detection System (PS-03)

An AI-powered hybrid system developed for the **Bihar Cyber Hackathon 2026**, organized by the **Cyber Crime and Security Unit (CCSU), Bihar Police, in collaboration with C-DAC Patna**.

## 📌 Problem Statement: PS-03 Disinformation Detection
This project identifies coordinated misinformation, fake news rumors, and viral clickbait in public social media posts using a hybrid evaluation pipeline (Rule Engine + Machine Learning).

---

## 🏗️ System Architecture

Our solution combines two independent verification layers to calculate a **Hybrid Disinformation Risk Score**:

1. **Rule-Based Heuristic Engine (40% Weight):** Evaluates text formatting, excessive punctuation (`!`), capitalization patterns, suspicious URLs (`http://`, `bit.ly`), and flagged clickbait/rumor keywords.
2. **Machine Learning Classifier (60% Weight):** Uses TF-IDF Vectorization combined with a Logistic Regression model trained on categorized dataset samples (`real` vs `fake`).
