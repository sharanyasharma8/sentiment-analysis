# Sentiment Analysis

A simple interactive Python sentiment analyzer that uses TextBlob to assign a polarity score and a Positive, Negative, or Neutral label to each submitted text.

## Current functionality

- Accepts text one sentence or message at a time through the command line.
- Uses TextBlob's built-in sentiment analyzer to obtain a polarity score.
- Labels scores above zero as Positive, scores below zero as Negative, and a score of exactly zero as Neutral.
- Prints the label and polarity score to two decimal places.
- Continues until the user enters `exit`.

The repository also includes `sample2.txt`, a small collection of example sentences. The command-line program does not load this file automatically.

## Requirements

- Python 3.8 or newer
- TextBlob

Install the dependency:

```bash
python -m pip install textblob
```

## Run locally

From the repository root:

```bash
python sentiment_analyzer.py
```

Enter a sentence or short message at the prompt. Type `exit` to stop.

## How the score is interpreted

TextBlob returns a polarity value in the range from -1.0 to 1.0. The application maps positive values to Positive, negative values to Negative, and zero to Neutral. The score is a general text-polarity signal and does not explain which words or phrases influenced the result.

## Project structure

- `sentiment_analyzer.py`: sentiment scoring and interactive command-line interface.
- `sample2.txt`: example sentences for manual testing.
- `README.md`: setup instructions and implementation scope.

## Scope and limitations

This is a lightweight rule-based sentiment demonstration, not a trained domain-specific model. It does not perform aspect-based sentiment analysis, emotion classification, sarcasm detection, multilingual evaluation, model training, or batch processing. Results can be unreliable for irony, context-dependent language, mixed opinions, and specialized domains.