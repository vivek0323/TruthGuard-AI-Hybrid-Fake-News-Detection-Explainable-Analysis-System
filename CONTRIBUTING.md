# Contributing to TruthGuard

Reproduce the issue locally using the README. Open an issue describing
the input type, Python version, expected result and actual result. Remove
keys, personal documents and private article text from examples and logs.

Create a branch for one change. Run `python -m compileall -q app.py train_model.py test_gemini.py`.
For extraction changes, compare a public sample in PDF and image form.
For model changes, report the dataset source, split, random seed, precision,
recall and F1 on held-out data. Explain differences from the previous model.

In your pull request, include the problem, changes and checks performed.
Keep secrets, analysis history and unrelated model binaries out of commits.
