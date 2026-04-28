NeuroDrift-AI/
│
├── app.py                       # Main Streamlit application
├── requirements.txt
├── README.md
├── .gitignore
│
├── assets/
│   ├── banner.png
│   ├── architecture.png
│   └── screenshots/
│
├── frontend/
│   ├── styles.css              # Nihira edit this file 
│   └── ui_components.py        # Optional reusable cards/widgets
│
├── backend/
│   ├── simulator.py            # Generates behavioral task streams
│   ├── predictor.py            # Loads model and predicts drift
│   ├── preprocessing.py        # Scaling + sequence conversion
│   ├── explainability.py       # Feature contribution logic
│   └── report_generator.py     # PDF session report
│
├── deep_learning/
│   ├── train_model.py          # Full training pipeline
│   ├── model_architecture.py   # Conv1D + LSTM model
│   ├── synthetic_dataset.py    # Creates training data
│   └── saved_model/
│       ├── neurodrift_model.h5
│       └── scaler.pkl
│
├── data/
│   ├── behavioral_dataset.csv
│   └── sample_sessions.csv
│
└── outputs/
    ├── reports/
    └── logs/