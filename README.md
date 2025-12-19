# 🌍 Language Detection & Translation App

A web application that **detects the language of a given text** and **translates it into multiple target languages**, including **English, Hindi, French, Spanish, German, and Telugu**.

Built using **Streamlit**, **Scikit-learn**, and **Google Translate API**.

---

## ✨ Features

* 📝 Detects the language of user-input text using **Naive Bayes classifier**
* 🌐 Translates text into multiple languages using **Google Translate API**
* 🖥️ Side-by-side display of **original and translated text**
* 🇮🇳 Supports **popular Indian languages**, including Telugu
* 🎨 User-friendly and interactive interface with **Streamlit**

---

## 🛠️ Technologies Used

| Technology      | Purpose                              |
| --------------- | ------------------------------------ |
| 🐍 Python 3.x   | Programming language                 |
| 🌟 Streamlit    | Web interface                        |
| 📊 Scikit-learn | Language detection using Naive Bayes |
| 🔤 Googletrans  | Text translation                     |
| 💾 Pickle       | Model serialization                  |
| ✂️ Regex        | Text preprocessing                   |

---

## 📂 Dataset Used

* 📌 **Name of Dataset:** `YourDatasetName` (e.g., “Language Detection Dataset”)
* 🌐 **Source:** [Mention source if public, else “Custom dataset”]
* 🔢 **Number of samples:** `XXXX`
* 🏷️ **Languages covered:** English, Hindi, French, Spanish, German, Telugu, etc.
* 📑 **Features:** Text content, language label

---

## 🤖 Model Explanation

### 1️⃣ Language Detection – Naive Bayes

* **Type:** Multinomial Naive Bayes classifier from Scikit-learn
* **Input:** Preprocessed text converted into **bag-of-words vectors** using CountVectorizer
* **Output:** Predicted language label

**Steps:**

1. 🧹 Clean the text (remove special characters, numbers, lowercase)
2. 🔢 Convert text into **numerical vectors** using CountVectorizer
3. 🏷️ Predict the language using the trained **Naive Bayes model**

**Why Naive Bayes:** Works well for **text classification** and handles **high-dimensional text data efficiently**

### 2️⃣ Translation – Google Translator

* **Library:** Googletrans (Python wrapper for Google Translate API)
* **Input:** Text and target language code
* **Output:** Translated text in the target language

**How it works:**

* Sends the text to Google Translate service and returns the translated string

**Pros:** Supports 100+ languages, fast, reliable
**Cons:** Requires internet connection

---

## 🏗️ Application Architecture

```text
+------------------------+          +-------------------------+
|   📝 User Input Text    |          | 🌐 Target Language Select |
+------------------------+          +-------------------------+
           |                               |
           v                               v
  +---------------------+          +------------------------+
  | 🧹 Text Preprocessing|          |  Dropdown (English, ...)|
  +---------------------+          +------------------------+
           |                                   |
           v                                   v
  +---------------------+          +------------------------+
  | 🔢 CountVectorizer   |          | 🔤 Google Translator API |
  +---------------------+          +------------------------+
           |
           v
  +---------------------+
  | 🤖 Naive Bayes Model |
  | Predicts language   |
  +---------------------+
           |
           v
  +---------------------+
  | 🖥️ Streamlit UI      |
  | - Detected Language |
  | - Translated Text   |
  +---------------------+
```

---

## 🖼️ App Screenshots

* **Streamlit Interface:**

![App Screenshot](screenshots/app_screenshot.png)
*🖥️ Enter text, select language, and get translation.*

* **Power BI Dataset Visualization:**

![Power BI Chart](visuals/hr_dataset_chart.png)
*📊 Insights about the dataset used for language detection.*

---

## 🚀 Usage

1. Install dependencies:

```bash
pip install streamlit scikit-learn googletrans==4.0.0-rc1
```

2. Run the app:

```bash
streamlit run app.py
```

3. 📝 Enter text in the input box
4. 🌐 Select the target language from the dropdown
5. 🎯 Click **Detect & Translate** to see results side by side

---

## 🔮 Future Enhancements

* 📴 Add **offline translation** using pre-trained models like **MarianMT** or **NLLB**
* 🎤 Support **speech-to-text** and **text-to-speech**
* 📝 Provide **tone-aware translation** for emotions, slang, or formal/informal speech
* 📊 Display **confidence score
