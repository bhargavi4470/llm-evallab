# LLM EvalLab

A research-oriented platform for evaluating and benchmarking Large Language Models (LLMs) using standardized prompts, quantitative metrics, and interactive visualizations.

---

## Overview

LLM EvalLab enables researchers and developers to compare multiple Hugging Face language models on the same prompt and evaluate their performance using automated benchmarking metrics.

The platform focuses on **LLM evaluation**, not chatbot development, by providing reproducible experiments, latency analysis, semantic evaluation, and comparative visualizations.

---

## Key Features

- Compare multiple LLMs using identical prompts
- Automated benchmarking workflows
- Measure inference latency and response quality
- Evaluate outputs using:
  - BLEU
  - ROUGE
  - Semantic Similarity
- Interactive dashboards built with Streamlit
- Export benchmark results to CSV
- Modular architecture for future research extensions

---

## System Architecture

```text
LLM-EvalLab/
│
├── app.py
├── pages/
│   ├── dashboard.py
│   ├── experiment.py
│   ├── playground.py
│   ├── comparison.py
│   ├── evaluation.py
│   └── history.py
│
├── models/
│   ├── model_loader.py
│   ├── inference.py
│   ├── evaluation.py
│   └── prompt_templates.py
│
└── utils/
```

---

## Technology Stack

### Programming

- Python

### AI / Machine Learning

- PyTorch
- Hugging Face Transformers
- Sentence Transformers

### Evaluation

- ROUGE
- BLEU (NLTK)
- Semantic Similarity

### Frontend

- Streamlit

### Visualization

- Plotly

### Data Processing

- Pandas
- Scikit-learn

---

## Supported Models

Example models:

- HuggingFaceTB/SmolLM2-135M-Instruct
- Microsoft Phi-3 Mini
- Qwen2.5 Instruct

Additional Hugging Face models can be added through configuration.

---

## Evaluation Metrics

The platform benchmarks models using:

- Inference Latency
- BLEU Score
- ROUGE Score
- Semantic Similarity
- Response Quality Comparison

---

## Installation

```bash
git clone <repository-url>

cd llm-evallab

pip install -r requirements.txt

streamlit run app.py
```

---

## Usage

1. Select one or more LLMs.
2. Enter system and user prompts.
3. Configure generation parameters.
4. Run inference.
5. Compare responses.
6. Analyze evaluation metrics.
7. Export benchmark reports.

---

## Future Enhancements

- PEFT / LoRA model evaluation
- RAG evaluation workflows
- Batch evaluation on custom datasets
- Prompt optimization
- Fine-tuned model comparison

---

## Research Relevance

This project demonstrates practical experience with:

- Large Language Models (LLMs)
- Hugging Face Transformers
- Automated Model Evaluation
- AI Benchmarking
- Experiment Tracking
- Prompt Engineering
- Interactive AI Systems
- Modular AI Architecture

The modular design enables future integration of PEFT, LoRA, Retrieval-Augmented Generation (RAG), and fine-tuned models for advanced research workflows.

---

## License

MIT License
