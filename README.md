Student Performance Prediction using Machine Learning
=====================================================

📌 Project Overview
-------------------

This project implements an **end-to-end Machine Learning solution** to predict a student’s final academic performance (G3) using demographic, academic, and behavioral attributes.The trained model is deployed as a **Streamlit web application** that allows real-time prediction based on user inputs.

🎯 Problem Statement
--------------------

Educational institutions often struggle to identify students who may need academic support at an early stage.The objective of this project is to **predict final student grades** using Machine Learning techniques, enabling data-driven insights and early intervention.

📊 Dataset
----------

*   **Name:** Student Performance Dataset
    
*   **Source:** UCI Machine Learning Repository / Kaggle
    
*   **Records:** 395 students
    
*   **Features:** 33 attributes including:
    
    *   Demographics (age, gender, family size)
        
    *   Academic factors (study time, failures, absences)
        
    *   Lifestyle factors (health, free time, alcohol consumption)
        
    *   Previous grades (G1, G2)
        
*   **Target Variable:**
    
    *   G3 → Final Grade
        

🛠️ Technologies Used
---------------------

### Programming Language

*   Python
    

### Libraries & Tools

*   Pandas, NumPy – Data manipulation
    
*   Matplotlib, Seaborn – Data visualization
    
*   scikit-learn – Machine Learning models
    
*   Joblib – Model saving/loading
    
*   Streamlit – Web application development
    

🔄 Project Workflow
-------------------

1.  **Data Loading & Inspection**
    
    *   Loaded CSV dataset and verified schema
        
    *   Identified numerical and categorical features
        
2.  **Exploratory Data Analysis (EDA)**
    
    *   Analyzed grade distribution
        
    *   Studied relationships between study time, absences, and performance
        
    *   Visualized feature correlations
        
3.  **Data Preprocessing**
    
    *   One-hot encoded categorical variables
        
    *   Split data into training and testing sets
        
4.  **Model Training**
    
    *   Linear Regression
        
    *   Decision Tree Regressor
        
    *   Random Forest Regressor
        
5.  **Model Evaluation**
    
    *   Used **R² Score** and **Mean Squared Error (MSE)**
        
    *   Random Forest achieved the best performance
        
6.  **Deployment**
    
    *   Saved trained model using Joblib
        
    *   Built a Streamlit web app for real-time predictions
        

🤖 Machine Learning Models Used
-------------------------------

ModelDescriptionLinear RegressionBaseline regression modelDecision Tree RegressorCaptures non-linear relationshipsRandom Forest RegressorEnsemble model with highest accuracy

🌐 Web Application
------------------

The Streamlit application allows users to:

*   Enter key student attributes (age, study time, absences, prior grades)
    
*   Predict the final grade (G3) instantly
    
*   Interact with the trained ML model through a simple UI
    

📈 Results & Conclusion
-----------------------

*   **Random Forest Regressor** outperformed other models due to its ability to handle complex, non-linear feature interactions.
    
*   Prior academic performance (G1, G2) was the most influential factor in predicting final grades.
    
*   The project demonstrates a complete **Machine Learning lifecycle**, from data preprocessing to deployment.
    

📂 Project Structure
--------------------

Plain textANTLR4BashCC#CSSCoffeeScriptCMakeDartDjangoDockerEJSErlangGitGoGraphQLGroovyHTMLJavaJavaScriptJSONJSXKotlinLaTeXLessLuaMakefileMarkdownMATLABMarkupObjective-CPerlPHPPowerShell.propertiesProtocol BuffersPythonRRubySass (Sass)Sass (Scss)SchemeSQLShellSwiftSVGTSXTypeScriptWebAssemblyYAMLXML`   Student-Performance-Prediction/  │── app.py  │── student_performance_model.pkl  │── Student_Performance_Prediction.ipynb  │── requirements.txt  │── README.md   `

▶️ How to Run the Project
-------------------------

### 1\. Install Dependencies

Plain textANTLR4BashCC#CSSCoffeeScriptCMakeDartDjangoDockerEJSErlangGitGoGraphQLGroovyHTMLJavaJavaScriptJSONJSXKotlinLaTeXLessLuaMakefileMarkdownMATLABMarkupObjective-CPerlPHPPowerShell.propertiesProtocol BuffersPythonRRubySass (Sass)Sass (Scss)SchemeSQLShellSwiftSVGTSXTypeScriptWebAssemblyYAMLXML`   pip install -r requirements.txt   `

### 2\. Run the Streamlit App

Plain textANTLR4BashCC#CSSCoffeeScriptCMakeDartDjangoDockerEJSErlangGitGoGraphQLGroovyHTMLJavaJavaScriptJSONJSXKotlinLaTeXLessLuaMakefileMarkdownMATLABMarkupObjective-CPerlPHPPowerShell.propertiesProtocol BuffersPythonRRubySass (Sass)Sass (Scss)SchemeSQLShellSwiftSVGTSXTypeScriptWebAssemblyYAMLXML`   streamlit run app.py   `

🧠 Key Learnings
----------------

*   End-to-end Machine Learning workflow
    
*   Handling real-world datasets
    
*   Feature encoding and model evaluation
    
*   Deploying ML models using Streamlit
    

👤 Author
---------

**Rahul Santosh Jagtap**Computer Science Engineering (Artificial Intelligence)Aspiring Machine Learning Engineer

📄 Resume-Ready Description
---------------------------

> Built and deployed an end-to-end Machine Learning project to predict student academic performance using Python, scikit-learn, and Streamlit, including data preprocessing, model training, evaluation, and web-based deployment.