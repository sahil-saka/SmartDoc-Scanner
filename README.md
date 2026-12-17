# SmartDoc Scanner & Summarizer
FY MCA project combining Python, ML and deep learning.
Run pip install -r requirements.txt, python datasets/create_dataset.py, python train_classifier.py, then streamlit run app.py.
English OCR uses pretrained RapidOCR neural networks on CPU using ONNX Runtime. The 80 manually authored labelled examples are for teaching, not a real-world benchmark. Registration, login, guest access and per-user history use SQLite. Passwords use salted PBKDF2 hashes. Railway mounts persistent storage at /data; locally the database is smartdoc.db. Authentication is session-based (refresh may require login again). Only summaries and metadata are saved, not original files. Summarization sends extracted text to Google Gemini and requires internet access.
Set GEMINI_API_KEY as a server environment variable for Gemini summaries (required). GEMINI_MODEL optionally overrides gemini-3.5-flash-lite. Never commit the key.

Run python test_database.py to check account and history isolation. This is an educational demo; use unique demo passwords rather than real account passwords.
