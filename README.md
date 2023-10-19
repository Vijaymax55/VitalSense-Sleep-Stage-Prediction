# Sleep Cycle Prediction and Monitoring System

This project aims to develop a system for predicting and monitoring sleep cycles using image data from sleep-tracking devices. Understanding sleep stages, such as Awake, REM, Light Sleep1, Light Sleep2, and Deep Sleep, is crucial for improving sleep quality and addressing sleep-related issues. This README file provides an overview of the project and explains the key components and scripts used for data processing and modeling.

## Project Overview

Sleep is a vital aspect of human health, and understanding sleep stages can lead to insights for better sleep quality and addressing sleep disorders. This project focuses on processing sleep data from image sources and building a sleep cycle prediction model. The key sleep stages considered are:

- **Awake**: The stage when a person is conscious and not asleep.
- **REM (Rapid Eye Movement)**: A stage associated with vivid dreams and rapid eye movements.
- **Light Sleep 1**: A sleep stage characterized by slower brain waves, making it easier to wake from. During this stage, you are in a relatively light state of sleep, and external stimuli may more readily disrupt your slumber.

- **Light Sleep 2**: Similar to Light Sleep 1, Light Sleep 2 is also characterized by slower brain waves and is easier to wake from. This stage represents a continuation of lighter sleep and is part of the transitional phase between wakefulness and deeper sleep stages.
- **Deep Sleep**: A stage of restorative sleep, where the body undergoes physical repair and growth.

## Components of the Project

### Dashboard to CSV File

The `dashboard_to_csv.py` script processes sleep data from an image source and converts it into a structured CSV file. It does the following:

- Identifies pixel colors associated with sleep stages (Awake, REM, Light Sleep, and Deep Sleep).
- Analyzes the image data to determine sleep stages based on pixel color.
- Extracts timing data and maps it to sleep stages.
- Converts the data into a CSV file, including start and end times for each sleep stage.

### Preprocessing

The `preprocessing.py` script pre-processes the sleep data and combines it with data from other sources, such as physiological measurements. It does the following:

- Merges data from CSV files containing sleep stage information.
- Converts the "Timestamp" column to datetime format and adjusts time values.
- Merges this data with the main dataset.

### Sleep Cycle Prediction Model

The `sleep_cycle_prediction.py` script builds a sleep cycle prediction model using the Explainable Boosting Machine (EBM). It does the following:

- Loads the pre-processed sleep data.
- Encodes sleep stage labels.
- Splits the data into training and testing sets.
- Standardizes the feature data.
- Trains a Gradient Boosting Classifier to predict sleep stages.
- Evaluates the model's accuracy on the testing data.

## Getting Started

To use this project, follow these steps:

1. Run the `dashboard_to_csv.py` script to process sleep data and generate a CSV file.
2. Run the `preprocessing.py` script to pre-process and merge sleep data with other relevant data.
3. Run the `sleep_cycle_prediction.py` script to build and evaluate the sleep cycle prediction model.

## Contributions and Contact

This project welcomes contributions from the open-source community. If you have ideas for improving the system or want to report issues, please reach out to the project maintainers.

## License

This project is open source and is released under a specific license. Please refer to the LICENSE file for details on how you can use and distribute this code.

Thank you for your interest in our sleep cycle prediction and monitoring system! We hope it contributes to better understanding and improving sleep quality.

---

For reference, here are the code snippets provided in your project:

- `dashboard_to_csv.py`: Converts sleep data from an image source to CSV.
- `preprocessing.py`: Pre-processes and merges sleep data with other sources.
- `sleep_cycle_prediction.py`: Builds a sleep cycle prediction model using the Explainable Boosting Machine.
