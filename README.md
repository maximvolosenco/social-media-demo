## Running docker image

### Pull docker image
```bash
docker pull maximvol/social-media-demo:latest
```

### Run docker image with my openai apikey and gpt-4 model (I am not using subscription, results can show low quality)
```bash
docker run -p 8501:8501 maximvol/social-media-demo
```

### Run docker image with your OPENAI_API_KEY and/or MODEL_NAME
```bash
docker run -p 8501:8501 -e OPENAI_API_KEY=your_openai_api_key -e MODEL_NAME=model_name maximvol/social-media-demo
```

## ✨First time set up

Create a virtual environment:

```bash
python -m venv venv
```

Activate vitual environment:

```bash
venv/Scripts/activate
```

Install all required libraries:

```bash
pip install -r requirements.txt
```

## 🚀Running the project

Create .env file. Create MODEL_NAME and OPEN_AI_KEY variables.

The project can be started with the following command in terminal: 

```bash
streamlit run main.py
```