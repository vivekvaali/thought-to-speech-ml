# 🧠 Thought-to-Speech: An EEG-Inspired Assistive Communication System Using Machine Learning

An AI/ML-based educational prototype that demonstrates how simulated EEG-like signals can be classified into predefined communication commands and converted into spoken English.

**Live Application:** [Try the Streamlit App](https://thought-to-speech-ml-4frxgdaxvn9twffycsryuq.streamlit.app/)

**GitHub Repository:** [thought-to-speech-ml](https://github.com/vivekvaali/thought-to-speech-ml)

---

## 📌 Project Overview

Communication can be challenging for individuals who have difficulty expressing their needs verbally.

This project demonstrates an assistive communication concept using machine learning and text-to-speech technology.

The system provides two modes:

1. **Communication Mode:** Users can select from 25 predefined communication messages and convert them into spoken English.
2. **Simulated ML Mode:** The application generates artificial four-channel EEG-inspired signals, extracts signal features, uses a trained Random Forest classifier to predict a communication command, and generates speech from the predicted message.

**Important:** This is an educational prototype. The machine learning component uses artificially generated signals, not real EEG recordings. It does not read actual brain activity or decode unrestricted human thoughts.

## 🎯 Project Objectives

- Develop an assistive communication demonstration.
- Generate simulated multi-channel EEG-inspired signals.
- Perform signal feature extraction.
- Train and evaluate machine learning classification models.
- Predict predefined communication commands.
- Convert predicted messages into spoken English.
- Build an interactive application using Streamlit.

## ⚙️ System Architecture

```text
          User Interface
                |
       Select Application Mode
                |
       ---------------------
       |                   |
 Communication         Simulated ML
     Mode                  Mode
       |                    |
 Select Message       Generate Artificial
       |               4-Channel Signal
       |                    |
       |              Feature Extraction
       |                    |
       |             40 Extracted Features
       |                    |
       |            Random Forest Model
       |                    |
       |            Predicted Command
       |                    |
       ---------------------
                |
          Text-to-Speech
                |
         Spoken Audio Output
```

## 🧠 Communication Commands

The application supports 25 predefined messages across five categories.

| Category | Example messages |
|---|---|
| Basic Needs | I need water, I am hungry, I need food |
| Medical Assistance | I need help, I need a doctor, I am feeling pain |
| Daily Communication | Good morning, Yes, No, Please wait |
| Emotions and Feelings | I am happy, I am sad, I am scared |
| Family and Social Communication | Call my mother, Call my father, I need company |

## 🔬 Signal Generation

The machine learning demonstration uses synthetic EEG-inspired signals.

**Signal configuration:**

- Number of channels: 4
- Sampling rate: 256 Hz
- Signal duration: 2 seconds
- Time points per channel: 512
- Communication classes: 25
- Training samples: 2,500

The generated signals combine multiple sinusoidal frequency components, random noise, frequency variation, and low-frequency drift.

These signals are artificially generated for demonstrating the machine learning pipeline.

## 📊 Feature Extraction

Ten features are extracted independently from each of the four channels, producing a total of 40 features.

| Feature | Description |
|---|---|
| Mean | Average signal value |
| Standard Deviation | Measures signal variation |
| Variance | Measures signal dispersion |
| RMS | Root Mean Square amplitude |
| Minimum | Lowest signal value |
| Maximum | Highest signal value |
| Peak-to-Peak | Difference between maximum and minimum |
| Zero-Crossing Rate | Frequency of signal sign changes |
| Dominant Frequency | Frequency with the strongest spectral magnitude |
| Spectral Centroid | Weighted average frequency |

The extracted features are passed to the trained machine learning model for classification.

## 🤖 Machine Learning Models

Two classification algorithms were explored:

**1. Support Vector Machine (SVM)**

- StandardScaler preprocessing
- RBF kernel
- C = 10
- Gamma = scale

**2. Random Forest Classifier**

- 300 decision trees
- Balanced class weights
- Fixed random state for reproducibility

The Random Forest model was selected for the final application based on its evaluation results.

## 📈 Model Evaluation

The following results were obtained during model testing in Google Colab.

| Evaluation | Accuracy |
|---|---:|
| Original held-out test set | 100.0% |
| Fresh simulated-sample test (500 samples) | 95.2% |

### Evaluation Details

- Original dataset: 2,500 synthetic samples.
- Training set: 2,000 samples.
- Original test set: 500 samples.
- Fresh simulated-sample test: 500 newly generated samples.
- Fresh test correct predictions: 476 out of 500.

**Important limitation:** Both evaluations use artificially generated signals based on the same signal-generation approach. These accuracy figures do not demonstrate performance on real EEG recordings or actual human brain activity.

## 🖥️ Streamlit Application

The application provides an interactive interface with two operating modes.

### 1. Communication Mode

Users can select a message from the communication board and generate spoken audio.

### 2. Simulated ML Mode

The application performs the following operations:

1. Select a predefined communication command.
2. Generate a four-channel artificial signal.
3. Visualize the generated signal waveforms.
4. Extract 40 signal features.
5. Display the extracted feature table.
6. Download the extracted features as a CSV file.
7. Predict the communication command using Random Forest.
8. Convert the predicted message into spoken English.

## 📸 Application Screenshots

### 1. Application Home Page

![Application Home](assets/application_screenshots/application_home.png)

### 2. Four-Channel Signal Visualization

![Signal Visualization](assets/application_screenshots/signal_visualization.png)

### 3. Extracted Signal Features

![Feature Extraction](assets/application_screenshots/feature_extraction.png)

### 4. Random Forest Prediction and Speech Output

![Prediction and Speech Output](assets/application_screenshots/prediction_and_speech.png)

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| NumPy | Numerical operations and signal generation |
| Pandas | Feature data handling |
| Matplotlib | Signal visualization |
| Scikit-learn | Machine learning and model evaluation |
| Joblib | Model serialization |
| gTTS | Text-to-speech conversion |
| Streamlit | Interactive web application |
| Google Colab | Model development and experimentation |
| GitHub | Version control and project hosting |
| Streamlit Community Cloud | Application deployment |

## 📁 Project Structure

```text
thought-to-speech-ml/
│
├── app/
│   └── streamlit_app.py
│
├── assets/
│   └── application_screenshots/
│       ├── .gitkeep
│       ├── application_home.png
│       ├── signal_visualization.png
│       ├── feature_extraction.png
│       └── prediction_and_speech.png
│
├── models/
│   ├── README.md
│   ├── communication_commands.pkl
│   └── random_forest_model.pkl.gz
│
├── src/
│   ├── __init__.py
│   ├── feature_extraction.py
│   ├── model_prediction.py
│   ├── signal_generation.py
│   └── speech_output.py
│
├── README.md
└── requirements.txt
```

## 🚀 Installation and Execution

### Prerequisites

- Python 3.10 or later
- Git
- Internet connection for gTTS speech generation

### Step 1: Clone the repository

```bash
git clone https://github.com/vivekvaali/thought-to-speech-ml.git
```

### Step 2: Navigate to the project directory

```bash
cd thought-to-speech-ml
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the application

```bash
streamlit run app/streamlit_app.py
```

The application will open in your browser.

## 🔮 Future Enhancements

- Integration with real EEG acquisition hardware.
- Collection of properly labelled real EEG datasets.
- Evaluation using subject-independent validation.
- Exploration of additional signal-processing and classification methods.
- Improved speech customization and multilingual support.
- More communication commands and personalization options.
- Testing with appropriate assistive-technology users and specialists.

These enhancements would require additional data collection, validation, and safety testing.

## ⚠️ Limitations

- The current ML pipeline uses synthetic signals rather than real EEG recordings.
- Each signal is generated using a predefined command ID.
- The classifier identifies patterns created by the simulation; it does not independently identify a person's intended message.
- The reported accuracy values apply only to the synthetic experiments.
- The application is an educational demonstration, not a clinically validated assistive device.

## 👨‍💻 Author

**Vivek N K**

B.E. – Information Science and Engineering

GitHub: [vivekvaali](https://github.com/vivekvaali)

LinkedIn: [Vivek N K](https://www.linkedin.com/in/vivek-n-k-529101335/)

---

⭐ If you find this project interesting, feel free to explore the repository and try the live application.
