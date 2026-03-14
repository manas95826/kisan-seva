# Kisan Seva - Farmer Assistant

A comprehensive agricultural assistant powered by AI to help farmers with crop recommendations, disease detection, and farming best practices.

## Features

- 🌾 **Crop Recommendation**: AI-powered suggestions for optimal crop selection based on soil conditions, climate, and market trends
- 🩺 **Disease Detection**: Identify plant diseases from images using computer vision
- 📊 **Market Insights**: Real-time crop prices and market trends
- 🌱 **Farming Guidance**: Best practices for cultivation, irrigation, and fertilization
- 💬 **Multilingual Support**: Interact in multiple regional languages

## Tech Stack

- **Backend**: Python with FastAPI
- **AI/ML**: 
  - ONNX models for efficient inference
  - Qdrant vector database for semantic search
  - NLP models for text processing
- **Database**: Qdrant (vector database)
- **Frontend**: Web interface (to be implemented)

## Project Structure

```
farmer_assistant/
├── app/
│   ├── api.py          # API endpoints
│   ├── data.py         # Data processing utilities
│   └── main.py         # Main application entry point
├── onnx_model/         # AI model files (gitignored)
├── qdrant_data/        # Vector database data (gitignored)
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

## Setup Instructions

### Prerequisites

- Python 3.8+
- Git

### Installation

1. Clone the repository:
```bash
git clone https://github.com/manas95826/kisan-seva.git
cd kisan-seva
```

2. Create and activate virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

### Running the Application

1. Start the FastAPI server:
```bash
cd farmer_assistant
python main.py
```

2. Access the API documentation at `http://localhost:8000/docs`

## API Endpoints

- `GET /` - Health check
- `POST /predict` - Get crop recommendations
- `POST /detect-disease` - Detect plant diseases from images
- `GET /market-prices` - Get current market prices

## Data Management

- **Vector Database**: Uses Qdrant for storing and retrieving agricultural data embeddings
- **AI Models**: ONNX format for efficient inference
- **Data Sources**: Agricultural datasets, market data, weather information

## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Commit changes: `git commit -m "Add feature description"`
4. Push to branch: `git push origin feature-name`
5. Submit a pull request

## Guidelines

- Follow PEP 8 for Python code style
- Add appropriate tests for new features
- Update documentation for API changes
- Ensure all sensitive data is properly gitignored

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Contact

For questions, suggestions, or support, please:
- Create an issue on GitHub
- Contact: [Your Email]

## Acknowledgments

- Farmers and agricultural experts for domain knowledge
- Open source AI/ML communities
- Agricultural research organizations

---

**Note**: Large data files (models, database files) are excluded from version control for performance reasons. They need to be downloaded/set up separately as part of the deployment process.
