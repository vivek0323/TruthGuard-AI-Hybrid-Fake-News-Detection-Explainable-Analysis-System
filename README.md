# TruthGuard AI

TruthGuard is a Flask app for exploring how machine learning classifies news
articles. Upload a PDF or an image. PyPDF2 or Tesseract extracts the text,
a TF-IDF vectorizer converts it into features, and a trained classifier
predicts a label. Gemini provides a separate analysis of claims and language.

The label is a model prediction. The generated commentary can be wrong and
does not explain the classifier's internal decisions. Verify claims using
independent sources. When Gemini is enabled, the first 3,000 characters are sent to Google for analysis. Use only
public, non-sensitive samples.

## How training works

The training script compares logistic regression, Multinomial Naive Bayes,
Linear SVM, Random Forest, KNN and XGBoost. It saves the classifier with
the highest F1 score on the evaluation split. That score is used for model
selection and should not be treated as an independent estimate of accuracy.

## Local setup

Install Python 3.11 and Tesseract OCR. On macOS with Homebrew, run
`brew install tesseract`. Ensure `tesseract --version` works or set
`TESSERACT_CMD` to the full executable path.

```bash
git clone https://github.com/vivek0323/TruthGuard-AI-Hybrid-Fake-News-Detection-Explainable-Analysis-System.git
cd TruthGuard-AI-Hybrid-Fake-News-Detection-Explainable-Analysis-System
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows PowerShell, use `py -3.11 -m venv .venv` and activate with
`.venv\Scripts\Activate.ps1` before installing dependencies.

## Run locally

Only load joblib files you trust. To regenerate the model and vectorizer
from the included CSV files, run `python train_model.py` in the same environment.
This replaces both model files and may download NLTK resources.

Run `python app.py` for local classification without a key. To enable optional Gemini analysis, create a private Gemini API key in Google AI Studio. In macOS Terminal
using zsh, enter the following and paste your key at the hidden prompt.

```zsh
read -s "GEMINI_API_KEY?Gemini API key: "
export GEMINI_API_KEY
python app.py
```

For other shells, set the GEMINI_API_KEY environment variable using your
shell's secret prompt or a credential manager. If necessary, set GEMINI_MODEL
to a model available to your account. Never commit credentials.

Visit http://127.0.0.1:5000 and try a short text PDF and a clear image
of the same article. Compare the outputs to check for OCR errors.
Running `python test_gemini.py` makes a live API request and may incur costs.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for testing and pull request guidance.

## License

TruthGuard's original source code and accompanying documentation are available
under the [MIT License](LICENSE).

This license excludes datasets, trained models, serialized vectorizers and
third-party assets or dependencies. Check their respective terms before reuse
or redistribution.
