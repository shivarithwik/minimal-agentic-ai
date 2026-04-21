# Minimal Agentic AI System using LangGraph

## Overview
This project demonstrates a minimal Agentic AI system built using LangGraph and a modular LLM interface.

## Features
- Supports Groq (free LLM)
- Extendable to Gemini/OpenRouter
- Simple workflow: Input → LLM → Output

## Project Structure
- llm.py: LLM configuration
- notebooks/: LangGraph implementation
- data/: Research notes

## How to Run
1. Install dependencies:
   pip install langgraph langchain langchain-groq

2. Set API Key:
   export GROQ_API_KEY=your_key

3. Run notebook:
   notebooks/experiments.ipynb