# 📊 Codveda Technology — Data Analytics Internship Projects

A complete collection of **Data Analytics Internship projects** completed at **Codveda Technology**, covering data preprocessing, exploratory data analysis, statistical analysis, machine learning, clustering, classification, and NLP.

---

## 📌 Executive Summary

This repository contains the projects and tasks completed during my **Data Analytics Internship at Codveda Technology**.

The internship provided hands-on experience in solving real-world data analytics and machine learning problems using **Python and its data science ecosystem**.

The work is organized into three progressive levels:

* **Level 1 — Basic:** Data ingestion, data cleaning, exploratory data analysis (EDA), and visualization
* **Level 2 — Intermediate:** Linear regression and unsupervised machine learning using K-Means clustering
* **Level 3 — Advanced:** Classification models and Natural Language Processing (NLP) for sentiment analysis

The projects demonstrate an end-to-end analytical workflow, starting from raw data and preprocessing and progressing toward statistical modeling, machine learning, and text analytics.

---

## 🎯 Internship Objectives

The major objectives of this internship were to:

* Understand and implement an end-to-end data analytics workflow
* Work with real-world datasets and raw data
* Perform data cleaning and preprocessing
* Conduct exploratory data analysis
* Identify relationships and patterns within datasets
* Create meaningful data visualizations
* Apply statistical and machine learning techniques
* Perform supervised and unsupervised learning
* Evaluate machine learning models
* Apply NLP techniques to textual data
* Communicate analytical findings effectively

---

# 🗂️ Repository Structure

```text
Codveda_Data_Analytics_Internship/
│
├── iris.csv
├── README.md
│
├── Level_1/
│   ├── task_level1.py
│   ├── iris_cleaned.csv
│   ├── correlation_heatmap.png
│   └── iris_pairplot.png
│
├── Level_2/
│   ├── task_level2.py
│   ├── regression_plot.png
│   ├── elbow_plot.png
│   └── kmeans_clusters.png
│
└── Level_3/
    └── task_level3.py
```

---

# 🟢 Level 1 — Basic Data Analytics

## 📌 Overview

Level 1 focuses on the fundamentals of data analytics, including:

* Dataset ingestion
* Data inspection
* Data cleaning
* Exploratory Data Analysis
* Statistical analysis
* Data visualization
* Feature correlation analysis

The **Fisher's Iris Dataset** was used for the analysis.

---

## 📂 Dataset

The Iris dataset contains measurements of iris flowers from three different species:

* Setosa
* Versicolor
* Virginica

### Features

| Feature      | Description         |
| ------------ | ------------------- |
| Sepal Length | Length of the sepal |
| Sepal Width  | Width of the sepal  |
| Petal Length | Length of the petal |
| Petal Width  | Width of the petal  |
| Species      | Iris flower species |

---

## 🔧 Data Preprocessing

The following preprocessing steps were performed:

* Loaded the raw CSV dataset
* Inspected dataset structure
* Checked data types
* Checked for missing values
* Checked for duplicate records
* Cleaned the dataset
* Prepared the processed data for analysis

The cleaned dataset was exported as:

```text
iris_cleaned.csv
```

---

## 📊 Exploratory Data Analysis

EDA was performed to understand:

* Feature distributions
* Relationships between variables
* Species-level differences
* Correlations between numerical features

### Correlation Heatmap

The Pearson correlation matrix was visualized using a heatmap to identify relationships between numerical features.

```text
correlation_heatmap.png
```

### Pairplot

A pairplot was generated to visualize feature relationships and identify patterns between different Iris species.

```text
iris_pairplot.png
```

---

# 🟡 Level 2 — Intermediate Machine Learning

## 📌 Overview

Level 2 introduces machine learning techniques for both **prediction** and **unsupervised clustering**.

The following techniques were implemented:

1. Linear Regression
2. K-Means Clustering

---

# 📈 Linear Regression

Linear Regression was used to analyze the relationship between selected numerical features and perform prediction.

### Workflow

```text
Dataset
   ↓
Data Preparation
   ↓
Feature Selection
   ↓
Train/Test Split
   ↓
Linear Regression
   ↓
Prediction
   ↓
Model Evaluation
   ↓
Visualization
```

The regression results were visualized using:

```text
regression_plot.png
```

This helped demonstrate how one numerical feature can be predicted using another related feature.

---

# 🔵 K-Means Clustering

K-Means clustering was implemented to discover natural groupings within the Iris dataset without using the target species labels.

### Clustering Workflow

```text
Dataset
   ↓
Feature Selection
   ↓
Feature Scaling
   ↓
Determine Optimal K
   ↓
K-Means Clustering
   ↓
Cluster Assignment
   ↓
Visualization
```

---

## 📉 Elbow Method

The **Elbow Method** was used to determine a suitable number of clusters.

The relationship between:

* Number of clusters
* Within-Cluster Sum of Squares (WCSS)

was visualized using:

```text
elbow_plot.png
```

---

## 🔹 Cluster Visualization

After applying K-Means, the resulting clusters were visualized to understand the grouping of observations.

```text
kmeans_clusters.png
```

The clustering analysis demonstrates how unsupervised machine learning can identify meaningful patterns without explicitly providing class labels to the algorithm.

---

# 🔴 Level 3 — Advanced Data Analytics & Machine Learning

## 📌 Overview

Level 3 focuses on advanced analytics techniques, including:

* Supervised machine learning
* Classification
* Model evaluation
* Natural Language Processing
* Sentiment analysis

The implementation is contained in:

```text
Level_3/task_level3.py
```

---

# 🤖 Classification Models

Classification techniques were applied to predict the class/species of observations based on their available features.

The general workflow was:

```text
Dataset
   ↓
Data Preprocessing
   ↓
Feature Selection
   ↓
Train/Test Split
   ↓
Classification Model
   ↓
Predictions
   ↓
Model Evaluation
```

Classification performance was evaluated using appropriate metrics such as:

* Accuracy
* Precision
* Recall
* F1-Score
* Confusion Matrix

These metrics help determine how effectively the model distinguishes between different classes.

---

# 📝 NLP — Sentiment Analysis

Natural Language Processing was also explored as part of the advanced-level task.

The objective of sentiment analysis is to determine the sentiment expressed in textual data.

Typical sentiment categories include:

* Positive
* Negative
* Neutral

### NLP Workflow

```text
Text Data
   ↓
Text Cleaning
   ↓
Tokenization / Preprocessing
   ↓
Feature Representation
   ↓
Sentiment Analysis
   ↓
Sentiment Classification
```

This task provided practical exposure to applying data analytics techniques beyond structured numerical datasets.

---

# 🛠️ Technologies & Tools

The projects were implemented using the following technologies:

### Programming Language

* Python

### Data Analysis

* Pandas
* NumPy

### Data Visualization

* Matplotlib
* Seaborn

### Machine Learning

* Scikit-learn

### NLP

* Python NLP libraries and text-processing techniques

### Development Environment

* Jupyter Notebook / Python environment
* Git & GitHub

---

# 📦 Python Libraries

The primary libraries used throughout the internship projects include:

```text
pandas
numpy
matplotlib
seaborn
scikit-learn
```

Additional NLP-related libraries were used where required by the Level 3 implementation.

---

# 🚀 How to Run the Projects

## 1. Clone the Repository

```bash
git clone https://github.com/Shreyansh01234/Codveda_Data_Analytics_Internship.git
```

## 2. Navigate to the Project

```bash
cd Codveda_Data_Analytics_Internship
```

## 3. Install Required Libraries

```bash
pip install pandas numpy matplotlib seaborn scikit-learn
```

If the Level 3 NLP implementation requires additional libraries, install the corresponding packages used in `task_level3.py`.

## 4. Run Level 1

```bash
python Level_1/task_level1.py
```

## 5. Run Level 2

```bash
python Level_2/task_level2.py
```

## 6. Run Level 3

```bash
python Level_3/task_level3.py
```

---

# 📊 Key Skills Demonstrated

Through these internship projects, I gained practical experience in:

* Data Collection & Ingestion
* Data Cleaning
* Data Preprocessing
* Exploratory Data Analysis
* Statistical Analysis
* Data Visualization
* Correlation Analysis
* Feature Engineering
* Linear Regression
* K-Means Clustering
* Classification
* Model Evaluation
* Natural Language Processing
* Sentiment Analysis
* Python Programming
* Data Science Workflow
* Git & GitHub

---

# 💡 Key Learnings

This internship helped me understand how different stages of a data analytics workflow are connected.

### 1. Data Preparation

Raw data must be properly inspected and cleaned before meaningful analysis can be performed.

### 2. Exploratory Analysis

EDA helps identify patterns, relationships, distributions, and potential issues within a dataset.

### 3. Statistical & Predictive Analysis

Regression techniques can be used to understand relationships between variables and make predictions.

### 4. Unsupervised Learning

Clustering algorithms such as K-Means can discover hidden patterns and groups within data.

### 5. Supervised Learning

Classification models can learn from labeled data and predict the class of new observations.

### 6. NLP

Textual information can also be transformed and analyzed using Natural Language Processing techniques.

---

# 🏆 Internship Outcome

Successfully completed the assigned **Data Analytics Internship projects at Codveda Technology**, covering beginner to advanced analytical and machine learning concepts.

The projects demonstrate practical implementation of:

```text
Data Analytics
      ↓
Data Preprocessing
      ↓
EDA & Visualization
      ↓
Statistical Analysis
      ↓
Machine Learning
      ↓
Clustering
      ↓
Classification
      ↓
NLP & Sentiment Analysis
```

---

# 📁 Project Highlights

| Level   | Area               | Key Techniques                            |
| ------- | ------------------ | ----------------------------------------- |
| Level 1 | Data Analytics     | Cleaning, EDA, Visualization, Correlation |
| Level 2 | Machine Learning   | Linear Regression, K-Means                |
| Level 3 | Advanced Analytics | Classification, Model Evaluation, NLP     |

---

# 👨‍💻 Author

**Shreyansh Pandey**

B.Tech — Computer Science & Information Technology

Interested in:

* Data Analytics
* Data Science
* Python Development
* Machine Learning
* Artificial Intelligence

---

# 🔗 Connect With Me

* **GitHub:** [Shreyansh01234](https://github.com/Shreyansh01234)
* **LinkedIn:** [Add your LinkedIn profile URL here](https://www.linkedin.com/posts/shreyansh-pandey-224992338_machinelearning-datascience-predictiveanalytics-ugcPost-7489807058884648960-6iHN/?utm_source=share&utm_medium=member_desktop&rcm=ACoAAFTc07wByknWWplJEMFzNmhuguIHvgAltRQ)

---

# 📜 Internship

**Data Analytics Intern — Codveda Technology**

This repository contains the practical work completed as part of the Data Analytics Internship program.

---

## ⭐ Acknowledgement

I would like to thank **Codveda Technology** for providing the opportunity to work on practical data analytics and machine learning tasks and for gaining hands-on experience with the Python data science ecosystem.

---

## ⭐ Support

If you find this repository useful, consider giving it a ⭐ on GitHub.
