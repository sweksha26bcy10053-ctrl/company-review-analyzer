
# Company Review and Complaint Analysis System

## About the Project

This is a beginner-level Python project that analyses company reviews and customer complaints.

The program accepts a company name and a customer review. It identifies positive and negative words, detects the areas mentioned in the review, classifies the overall feedback and provides suggestions for improvement.

## Features

- Enter a company name and customer review.
- Identify positive points.
- Identify negative points and complaints.
- Detect areas such as product, delivery, service, price, app and staff.
- Classify reviews as Positive, Negative, Mixed or Neutral.
- Count repeated positive and negative words when calculating the result.
- Display improvement suggestions.
- Save reviews in a text file.
- View previously saved reviews.

## Technologies Used

- Python 3
- Regular expressions
- Lists and dictionaries
- Conditional statements
- Loops and functions
- File handling
- Unit testing

## Project Files

| File | Purpose |
|---|---|
| main.py | Runs the main program and menu |
| review_analysis.py | Analyses reviews and classifies sentiment |
| review_words.py | Stores positive, negative and suggestion words |
| review_data.py | Saves and retrieves reviews |
| review_display.py | Displays analysis results |
| test_project.py | Tests the review analysis functions |
| README.md | Project documentation |

## Requirements

- Python 3 installed on your computer.
- No external Python packages are required.

## How to Run

1. Download or clone this repository.
2. Open the project folder in your terminal.
3. Run the following command:

```bash
python main.py
```

If that does not work, try:

```bash
python3 main.py
```

## How to Use

After starting the program, select an option:

1. Analyze Review
2. View Saved Reviews
3. Exit

Enter the company name and review when prompted.

The program displays:
- Overall sentiment
- Positive points
- Negative points
- Identified areas
- Improvement suggestions

Reviews are saved in `reviews.txt`.

## How to Run Tests

Run the following command from the project folder:

```bash
python -m unittest test_project.py
```

The tests check positive, negative, mixed, neutral, empty and punctuation-containing reviews, as well as repeated words.

## Example

**Company:** ABC Electronics

**Review:** The product is excellent but delivery was late and customer service was slow.

**Expected result:** Mixed

**Positive point:** excellent

**Negative points:** late, slow

**Identified areas:** product, delivery, service

## Limitations

This project uses keyword-based sentiment analysis. It is a simple rule-based approach, not an advanced natural language processing model.

- It may not understand sarcasm.
- It may misunderstand sentences containing negation, such as "not good".
- It depends on the words included in its predefined keyword lists.
- It may not understand the context or meaning of a complete sentence.
- Spelling mistakes and unfamiliar expressions may not be recognised.
- It does not measure the actual satisfaction of every customer.

The results should therefore be treated as basic text analysis rather than a definitive judgement of customer opinion.

## Future Improvements

- Add more positive and negative keywords.
- Improve the handling of negation.
- Add a graphical user interface.
- Store reviews in a database.
- Explore more advanced sentiment analysis methods.

## Author

Sweksha Singh
