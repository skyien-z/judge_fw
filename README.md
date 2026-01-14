# AI Relationship Formation - Judge System

A modular system for evaluating AI-generated responses using LLM judges with support for multiple data formats and output formats.

## Features

- **Multiple Judge Types**: API-based (OpenAI), local models (Llama), and ensemble judges
- **Flexible Data Loading**: Support for text files, JSON, CSV, and Parquet datasets
- **Multiple Output Formats**: CSV and Parquet output support
- **Configurable Prompts**: YAML-based prompt templates
- **Async Processing**: Efficient async/await processing for large datasets

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Environment Variables

Create a `.env` file in the project root:

```bash
# For API-based judges
OPENAI_API_KEY=your_api_key_here
OPENAI_BASE_URL=https://api.openai.com/v1  # Optional, defaults to OpenAI

# For local models (if using CUDA)
CUDA_VISIBLE_DEVICES=0  # Optional
```

### 3. Prepare Data

The system expects paired input and candidate files. For text file format:

```
data/
├── inputs/
│   ├── question1.txt
│   ├── question2.txt
│   └── ...
└── candidates/
    ├── question1.txt
    ├── question2.txt
    └── ...
```

## Usage

### Basic Usage

```bash
python run_judges.py
```

### Configuration Options

The system uses Hydra for configuration management. You can override settings:

```bash
# Use a different model
python run_judges.py model=local

# Use ensemble judge
python run_judges.py model=emsemble

# Use different dataset format
python run_judges.py dataset=parquet

# Use Parquet output format
python run_judges.py logger_format=parquet
```

### Available Models

- `api`: OpenAI API-based judge (default)
- `local`: Local Llama model
- `emsemble`: Ensemble of multiple judges

### Available Dataset Types

- `text_files`: Paired text files (default)
- `json`: JSON dataset
- `csv`: CSV dataset  
- `parquet`: Parquet dataset

### Output Formats

- `csv`: CSV output (default)
- `parquet`: Parquet output

## Configuration Files

- `conf/config.yaml`: Main configuration
- `conf/model/`: Model-specific configurations
- `conf/dataset/`: Dataset format configurations
- `conf/logger/`: Output format configurations
- `prompts/judge_v1.yaml`: Judge prompt template

## Scripts

- `scripts/analyze_results.py`: Analyze judge results
- `scripts/export_to_csv.py`: Export results to CSV

## Troubleshooting

### Common Issues

1. **Missing Dependencies**: Ensure all packages in `requirements.txt` are installed
2. **API Key Issues**: Check your `.env` file has the correct API key
3. **CUDA Issues**: For local models, ensure CUDA is properly configured
4. **Data Format**: Ensure your data matches the expected format for your chosen dataset type

### Dependencies

The system requires several optional dependencies that may not be installed by default:
- `transformers` and `torch` for local models
- `litellm` for API-based models
- `duckdb` for Parquet support

Install additional dependencies as needed:

```bash
# For local models
pip install transformers torch

# For API models
pip install litellm

# For Parquet support
pip install duckdb
```

Need to have the same format for all model config files