# RAG-based Government Scheme Assistant

This project implements a basic Retrieval-Augmented Generation (RAG) system designed to answer user queries based on provided government scheme data.

## Features

* Loads and processes custom textual data (government schemes)
* Generates responses using an LLM based on contextual input
* Demonstrates the core concept of RAG: combining retrieved context with user queries

## Tech Stack

* Python
* Google Gemini API
* python-dotenv

## Project Structure

* `app.py`- Main application logic
* `data/sample.txt`- Source knowledge base
* `.env`- Environment variables (API key not included)

## Setup and Execution

1. Install dependencies:


pip install -r requirements.txt

2. Configure environment variables:
   Create a `.env` file and add:

GEMINI_API_KEY=your_api_key_here

3. Run the application:


python app.py


## Example Query

What is PM Kisan Yojana?

## Notes

This project is an ongoing effort to explore and improve Retrieval-Augmented Generation systems. The current implementation uses a small sample dataset, which will be expanded over time to include more comprehensive government scheme data. Future iterations will focus on improving response quality through better data curation, retrieval techniques, and potential fine-tuning approaches.

