# SmartDoc Scanner & Summarizer
FY MCA project combining Python, ML and deep learning.
Run pip install -r requirements.txt, python datasets/create_dataset.py, python train_classifier.py, then streamlit run app.py.
English OCR uses pretrained RapidOCR neural networks on CPU using ONNX Runtime. The 80 manually authored labelled examples are for teaching, not a real-world benchmark. Login and history are pending Firebase. External API summarization sends text to the provider; offline mode is default.