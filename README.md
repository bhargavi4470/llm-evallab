# LLM ResearchBench

Large Language Model Evaluation & Benchmarking Platform

## Project Overview

LLM ResearchBench is a production-ready AI research platform that allows researchers and engineers to compare multiple Large Language Models (LLMs) on the same prompt and benchmark their outputs. It provides an intuitive, high-fidelity UI (built with Streamlit) tailored for real-time telemetry, model performance comparison, and detailed evaluation metrics.

This is NOT a chatbot. This is a rigorous LLM evaluation framework designed for quantitative analysis of AI models using actual Hugging Face inference.

## Research Motivation

As the landscape of open-source and proprietary LLMs expands rapidly, researchers need a standardized, reproducible, and visually intuitive platform to compare models side-by-side. LLM ResearchBench solves this by providing:
- Real-time side-by-side generation.
- Empirical evaluation metrics (ROUGE, BLEU, Semantic Similarity).
- Throughput and latency profiling.

## Architecture

The platform separates frontend (Streamlit) from the backend logic (Inference, Evaluation) for modularity and scalability.

```text
LLM-ResearchBench/
├── app.py                     # Main application entry point
├── pages/                     # Streamlit multi-page routing
│   ├── dashboard.py           # KPIs and overview
│   ├── experiment.py          # Form to configure new experiments
│   ├── playground.py          # Side-by-side generation output
│   ├── comparison.py          # Radar charts and comparative data
│   ├── evaluation.py          # ROUGE, BLEU, and Semantic scores
│   └── history.py             # Log of past runs
├── models/
│   ├── model_loader.py        # Hugging Face dynamic loading & caching
│   ├── inference.py           # Generation logic and latency measurement
│   ├── evaluation.py          # Scoring using sentence-transformers and NLTK
│   └── prompt_templates.py    # Standardized system prompts
└── utils/                     # Configuration, logging, and storage utilities
```

## Features

- **Dashboard:** Telemetry on experiments run, average latency, and leaderboard rankings.
- **Experiment Setup:** Configure multi-model runs with adjustable hyperparameters (Temperature, Top P, Max Tokens).
- **Playground:** View side-by-side responses, latency, and token generation speed.
- **Model Comparison:** Visual radar charts and raw data tables to identify the Best Overall, Efficiency King, and Semantic Peak.
- **Evaluation:** Real metrics using `rouge-score`, `nltk` (BLEU), and `sentence-transformers` (Semantic Similarity).
- **Reports:** Export experiment data and metrics to CSV for further analysis.

## Technology Stack

- **Frontend:** Streamlit, HTML/CSS for custom UI styling.
- **Backend:** Python
- **AI / Inference:** PyTorch, Hugging Face Transformers (`AutoModelForCausalLM`)
- **Evaluation:** Sentence Transformers, ROUGE, NLTK (BLEU), Scikit-learn
- **Visualization:** Plotly
- **Data:** Pandas

## Supported Models

By default, the platform supports the following models (which can be run locally via Hugging Face):
- `HuggingFaceTB/SmolLM2-135M-Instruct`
- `microsoft/Phi-3-mini-4k-instruct`
- `Qwen/Qwen2.5-0.5B-Instruct`

*Future models require only a single configuration entry in `utils/config.py`.*

## Installation

1. Clone the repository.
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   streamlit run app.py
   ```

## Usage

1. Start at the **Dashboard** to see the system overview.
2. Navigate to **Experiments** to create a new benchmark run. Select models, define your system/user prompts, and adjust parameters.
3. Click "Run Experiment" to execute inference. The app will redirect to the **Playground** to show responses and latency in real-time.
4. Visit **Benchmarks** to view visual comparisons (Radar charts) between the models.
5. Check **Reports** to see raw evaluation metrics and export datasets.

## Future Improvements

- **PEFT / LoRA Integration:** Evaluate fine-tuned models alongside foundational models.
- **RAG Evaluation:** Add context-retrieval mechanisms and evaluate retrieval-augmented generation.
- **Prompt Optimization:** Automated tuning of prompts to maximize model performance on specific metrics.
- **Custom Datasets:** Batch evaluate models over custom JSONL datasets (e.g., HumanEval, MMLU subsets).

## License

MIT License
