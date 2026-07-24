# 🧠 LLM EvalLab
### Large Language Model Evaluation & Benchmarking Platform

<p align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch)
![Hugging Face](https://img.shields.io/badge/HuggingFace-FFD21E?style=for-the-badge&logo=huggingface)
![Transformers](https://img.shields.io/badge/Transformers-000000?style=for-the-badge)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly)

</p>

<p align="center">
A modular AI research platform for evaluating, benchmarking, and comparing multiple Large Language Models (LLMs) using standardized prompts, automated evaluation metrics, interactive dashboards, and experiment tracking.
</p>

---

# 📖 Overview

**LLM EvalLab** is an AI research platform designed for benchmarking and evaluating Large Language Models (LLMs). It enables researchers, developers, and AI engineers to compare multiple Hugging Face models using identical prompts while measuring latency, semantic similarity, response quality, and standard NLP evaluation metrics.

The application provides an intuitive **Streamlit-based interface** for prompt experimentation, benchmark visualization, experiment tracking, and report generation, making it suitable for AI research and model evaluation workflows.

---

# ✨ Features

- 🤖 Multi-LLM Comparison
- 📝 Prompt Playground
- 📊 Automated Benchmarking
- ⚡ Inference Latency Measurement
- 📈 Interactive Performance Dashboard
- 📚 Experiment Tracking
- 📄 Benchmark Report Generation
- 📤 Export Results to CSV
- 📉 BLEU Score Evaluation
- 📊 ROUGE Score Evaluation
- 🧠 Semantic Similarity Analysis
- 🎯 Response Quality Comparison
- 🔍 Side-by-Side Model Outputs
- 🖥️ Modular Streamlit Interface

---

# 🎯 Objectives

- Benchmark multiple LLMs under identical conditions
- Compare response quality across models
- Evaluate semantic similarity and text generation performance
- Measure inference latency and efficiency
- Track prompt experiments and historical results
- Generate reproducible AI benchmarking reports

---

# 🧠 System Architecture

```text
User Prompt
      │
      ▼
Prompt Configuration
      │
      ▼
Model Loader
(Hugging Face Transformers)
      │
      ▼
Multiple LLM Inference
      │
      ▼
Response Collection
      │
      ▼
Evaluation Metrics
(BLEU • ROUGE • Semantic Similarity • Latency)
      │
      ▼
Benchmark Dashboard
      │
      ▼
Experiment Reports & CSV Export
```

---

# 🛠️ Technology Stack

## Programming Language

- Python

## Framework

- Streamlit

## AI / Machine Learning

- PyTorch
- Hugging Face Transformers
- Sentence Transformers

## NLP Evaluation

- BLEU (NLTK)
- ROUGE
- Cosine Semantic Similarity

## Visualization

- Plotly
- Matplotlib

## Data Processing

- Pandas
- NumPy
- Scikit-learn

---

# 📂 Project Structure

```text
LLM-EvalLab/
│
├── app.py
│
├── pages/
│   ├── dashboard.py
│   ├── playground.py
│   ├── experiments.py
│   ├── benchmarks.py
│   └── reports.py
│
├── models/
│   ├── model_loader.py
│   ├── inference.py
│   ├── evaluator.py
│   └── prompt_templates.py
│
├── utils/
│   ├── metrics.py
│   ├── config.py
│   ├── helpers.py
│   └── logger.py
│
├── assets/
│   └── screenshots/
│       ├── dashboard.png
│       ├── playground.png
│       ├── experiments.png
│       ├── benchmarks.png
│       └── reports.png
│
├── requirements.txt
└── README.md
```

---

# 📸 Application Screenshots

## 🏠 Dashboard

<p align="center">
<img src="assets/screenshots/dashboard.png" width="900">
</p>

Displays an overview of available language models, recent benchmark runs, evaluation summaries, and experiment statistics.

---

## 📝 Prompt Playground

<p align="center">
<img src="assets/screenshots/playground.png" width="900">
</p>

Configure prompts, generation parameters, and compare responses from multiple language models side-by-side.

---

## 🧪 Experiment Tracking

<p align="center">
<img src="assets/screenshots/experiments.png" width="900">
</p>

Maintains experiment history, prompt configurations, inference latency, and generated responses for reproducible evaluation.

---

## 📊 Benchmark Results

<p align="center">
<img src="assets/screenshots/benchmarks.png" width="900">
</p>

Visualizes BLEU, ROUGE, semantic similarity, latency, and comparative model performance through interactive charts.

---

## 📄 Reports

<p align="center">
<img src="assets/screenshots/reports.png" width="900">
</p>

Export benchmark reports and evaluation metrics for research documentation and further analysis.

---

# 🤖 Supported Models

The project is currently tested with the following Hugging Face models:

- HuggingFaceTB/SmolLM2-135M-Instruct
- Microsoft/Phi-3-mini-4k-instruct
- Qwen/Qwen2.5-0.5B-Instruct

The modular architecture allows additional Hugging Face models to be integrated with minimal configuration.

---

# 📈 Evaluation Metrics

The platform evaluates language models using:

- Inference Latency
- BLEU Score
- ROUGE Score
- Semantic Similarity
- Response Length
- Token Generation Speed
- Comparative Response Quality
- Model Ranking

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/bhargavi4470/llm-evallab.git

cd llm-evallab
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run the Application

```bash
streamlit run app.py
```

---

# 💻 Usage

1. Launch the Streamlit application.
2. Select one or more language models.
3. Enter system and user prompts.
4. Configure generation parameters.
5. Run model inference.
6. Compare generated responses.
7. Evaluate benchmark metrics.
8. Save experiment history.
9. Export benchmark reports.

---

# 🔬 Research Applications

- Large Language Model Benchmarking
- Prompt Engineering Research
- Model Evaluation Pipelines
- NLP Performance Analysis
- Comparative AI Research
- Academic Experiments
- AI Model Performance Monitoring

---

# 🚀 Future Enhancements

- PEFT / LoRA Model Evaluation
- Retrieval-Augmented Generation (RAG) Evaluation
- Custom Dataset Benchmarking
- Batch Prompt Evaluation
- Automated Prompt Optimization

---

# 🎓 Research Relevance

This project demonstrates practical experience with:

- Large Language Models (LLMs)
- Hugging Face Transformers
- PyTorch-based Inference
- Automated Model Evaluation
- AI Benchmarking
- Prompt Engineering
- Experiment Tracking
- Interactive AI Dashboards
- Modular AI System Design

The modular architecture is designed to support future experimentation with PEFT, LoRA, Retrieval-Augmented Generation (RAG), and additional Hugging Face models.

---

# 👨‍💻 Developer

**Mangam Sai Ram Bhargavi**

- GitHub: https://github.com/bhargavi4470


---

# 📄 License

This project is licensed under the **MIT License**.

---

# ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.

Feedback and contributions are always welcome.
