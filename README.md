📋 Local Client Onboarding Assistant

A Streamlit-powered application designed to streamline the enterprise client onboarding process. Using a local FLAN-T5 Large Language Model (LLM), the app automatically generates professional client summaries, 3-step onboarding roadmaps, and formal welcome emails directly from a CSV data source.

✨ Key Features

•	Privacy-First AI: Runs entirely on your local machine using the transformers library. No client data is sent to external APIs (like OpenAI), ensuring data security and compliance.
•	Automated Summarization: Converts complex client notes and service requests into a single, professional requirement sentence.
•	Strategic Roadmapping: Generates a structured 3-step plan (Assessment, Implementation, Handover) tailored to the client's needs.
•	Enterprise Email Drafting: Creates formal, corporate-tone welcome emails ready for copy-pasting.
•	Interactive UI: User-friendly selection tool to browse through multiple client records in an uploaded CSV.

🛠️ Technical Architecture

The application follows a structured pipeline:
1.	Data Ingestion: Reads client records via a CSV uploader.
2.	Model Loading: Initializes the google/flan-t5-large model (cached for performance).
3.	Context Construction: Combines client data into specialized prompts.
4.	Generative Output: Produces three distinct business artifacts simultaneously.

🚀 Getting Started

Prerequisites
•	Python 3.8+
•	At least 8GB of RAM (16GB recommended for the 'large' model)
•	An internet connection (only for the initial model download)
Installation
1.	Clone or save the script as app.py.
2.	Install dependencies:
Bash
pip install streamlit pandas transformers torch torchvision torchaudio
Running the App
Bash
streamlit run app.py
Note: The first launch will take several minutes to download the ~3GB model weights from Hugging Face.

📂 CSV Requirements

To process files correctly, your CSV must include the following headers:
•	name: The primary contact person.
•	company: The client's organization name.
•	services_requested: The specific IT or business services they need.
•	notes: Detailed background information or specific requirements.

🧠 Model Parameters

The app uses specific generation settings to ensure high-quality business output:
•	Summarization: Uses do_sample=True with a repetition_penalty to avoid circular phrasing.
•	Email Generation: Uses do_sample=False (Greedy Search) to maintain a consistent, formal corporate tone.
•	N-Gram Blocking: Prevents the AI from repeating the same phrases within a single output.

