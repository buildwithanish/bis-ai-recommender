# BIS Standard Recommendation System - Accelerating MSE Compliance using AI

A hackathon-ready AI-powered web application that recommends the most relevant BIS standards from a product description. The project uses a lightweight Retrieval-Augmented Generation (RAG)-style pipeline with a small internal standards dataset, keyword-based vectorization, and ranked recommendations with explanations.

![Demo](demo.png)

## Project Overview

Micro and Small Enterprises (MSEs) often struggle to identify the right BIS standards for their products. The process can be slow, manual, and dependent on domain experts. This prototype simplifies that journey by accepting a natural-language product description and instantly returning the top BIS standards that best match the input.

## Problem Statement

For a manufacturer or supplier, finding the correct Bureau of Indian Standards (BIS) specification can be a time-consuming compliance task. A quick recommendation layer can reduce search effort, improve awareness, and speed up decision-making during product development, procurement, and certification preparation.

## Solution Approach

This project simulates a compact RAG workflow:

1. **Knowledge base**  
   A small internal dataset stores BIS standards for cement, steel, and concrete or aggregate use cases.

2. **Retrieval layer**  
   Product descriptions are converted into simple keyword vectors. The system uses FAISS-compatible similarity search to rank standards from the internal dataset.

3. **Routing logic**  
   The backend applies category detection:
   - If the description contains cement-related language, it returns cement standards.
   - If it contains steel-related language, it returns steel standards.
   - Otherwise, it defaults to concrete and aggregate standards.

4. **Generation-style response**  
   Instead of calling an external LLM, the app returns a structured explanation, matched keywords, and a fake confidence score for each recommendation.

This keeps the solution lightweight, explainable, and suitable for hackathon demos without any paid API dependency.

## Tech Stack

- **Backend:** Python, FastAPI
- **Frontend:** Streamlit
- **Vector Search:** FAISS-compatible retrieval with a NumPy fallback
- **Recommendation Logic:** Rule-based keyword matching
- **UI Theme:** Dark, card-based layout

## Features

- Product description input box
- `POST /recommend` API endpoint
- Simulated AI processing delay
- Top 3-5 recommended BIS standards
- Short explanation for every standard
- Explainability text with matched keywords
- Fake confidence scores for better demo storytelling
- Clean dark-themed interface for presentations and judging

## Mock BIS Dataset

The internal dataset includes the required standards and a few supporting entries for richer ranking:

### Cement
- IS 269 - Ordinary Portland Cement
- IS 8112 - 43 Grade Ordinary Portland Cement
- IS 12269 - 53 Grade Ordinary Portland Cement

### Steel
- IS 1786 - High Strength Deformed Steel Bars and Wires for Concrete Reinforcement
- IS 2062 - Hot Rolled Medium and High Tensile Structural Steel
- IS 432 (Part 1) - Mild Steel and Medium Tensile Steel Bars
- IS 800 - General Construction in Steel - Code of Practice

### Concrete & Aggregates
- IS 456 - Plain and Reinforced Concrete - Code of Practice
- IS 383 - Coarse and Fine Aggregate for Concrete
- IS 2386 - Methods of Test for Aggregates for Concrete

## Project Structure

```text
bis-ai-project/
├── backend/
│   ├── __init__.py
│   ├── data.py
│   ├── main.py
│   └── model.py
├── frontend/
│   ├── __init__.py
│   └── app.py
├── requirements.txt
├── README.md
└── demo.png
```

## Setup Instructions

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

> Note: `faiss-cpu` is installed automatically on non-Windows environments. On Windows, the app still runs using the built-in NumPy fallback while keeping the same retrieval behavior for demo purposes.

### 2. Run the backend

From the project root:

```bash
uvicorn backend.main:app --reload
```

The API will be available at:

- `http://127.0.0.1:8000`
- Swagger docs: `http://127.0.0.1:8000/docs`

### 3. Run the frontend

Open a new terminal in the same project root:

```bash
streamlit run frontend/app.py
```

The UI will open in your browser and call the backend at `http://localhost:8000` by default.

If needed, you can override the backend URL in PowerShell:

```bash
$env:BACKEND_URL="http://127.0.0.1:8000"
streamlit run frontend/app.py
```

## API Design

### Endpoint

`POST /recommend`

### Request Body

```json
{
  "product_description": "High-strength cement for structural columns and commercial building work"
}
```

### Sample Response

```json
{
  "query": "High-strength cement for structural columns and commercial building work",
  "detected_category": "Cement",
  "retrieval_mode": "FAISS keyword-vector retrieval",
  "processing_time_ms": 1403.57,
  "standards": [
    {
      "standard_id": "IS 12269",
      "title": "53 Grade Ordinary Portland Cement",
      "category": "Cement",
      "confidence_score": 0.93,
      "explanation": "Defines requirements for 53 grade OPC used in high-strength structural concrete works. Useful when the product hints at higher-strength cement needs for structural or commercial projects.",
      "explainability": "The system matched the query with the Cement category and found keyword overlap on: cement, high, strength, structural.",
      "matched_keywords": ["cement", "high", "strength", "structural"]
    }
  ]
}
```

## Example Inputs and Expected Outputs

### Example 1

**Input:**  
`High-strength cement for commercial columns`

**Likely Output:**  
IS 12269, IS 8112, IS 269

### Example 2

**Input:**  
`TMT bars for reinforced concrete buildings`

**Likely Output:**  
IS 1786, IS 432 (Part 1), IS 2062, IS 800

### Example 3

**Input:**  
`Crushed stone aggregate for ready-mix concrete`

**Likely Output:**  
IS 383, IS 2386, IS 456

## Why This Works Well for a Hackathon

- No external API key is required
- Simple retrieval logic is easy to explain to judges
- Fast enough for live demos
- Expandable into a full RAG system later with real embeddings and BIS documents
- Professional UI helps storytelling and presentation quality

## Future Scope

- Replace keyword vectors with sentence embeddings
- Ingest real BIS PDFs and chunk them for true RAG retrieval
- Add multilingual product descriptions
- Add standard download links and compliance checklists
- Support more sectors such as electrical goods, chemicals, and consumer products
- Add user authentication and history tracking for enterprise adoption

## Suggested Demo Script

1. Enter a product description such as `TMT bars for reinforced concrete`.
2. Click **Get Recommendations**.
3. Show how the system identifies the material category.
4. Highlight the returned standards, confidence score, and explainability text.
5. Explain how this can reduce compliance discovery time for MSEs.

## License

This project is intended for academic, prototype, and hackathon use.
