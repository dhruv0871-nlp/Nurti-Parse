# Nutri Parse

Intelligent Natural Language Processing for Nutrition Data.

Developed by **Dhruv**.

## Overview
Nutri Parse is a high-performance engine designed to convert unstructured meal entries into structured, machine-readable data. By leveraging state-of-the-art transformer models, it extracts food entities, quantities, and nutritional modifiers with high precision.

## Features
- **Semantic Extraction**: Converts natural language (e.g., "half a cup") into standardized decimals (0.5).
- **Multi-Entity Identification**: Detects multiple food items and their specific preparation methods within a single sentence.
- **Cross-Platform**: Includes both a React-based web dashboard and a standalone Python parsing library.
- **Schema Compliance**: Guaranteed JSON output for seamless integration with clinical or personal fitness databases.

## Technology Stack
- **Frontend**: React 19, TypeScript, Vite, Tailwind CSS 4.0, Framer Motion.
- **Backend/Scripting**: Python 3.10+, Pydantic v2.
- **Core Engine**: Neural Inference Core (Large Language Model integration).

## Getting Started

### Web Dashboard
1. Install dependencies: `npm install`
2. Configure your `API_KEY` in `.env`.
3. Start the dev server: `npm run dev`

### Python Library
1. Install requirements: `pip install -r requirements.txt`
2. Run the parser: `python nutri_parse.py`

## Developer
**Dhruv**
*Software Engineer | Data Analytics*
