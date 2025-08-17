# Crop-Recommendation-System-Using-Machine-Learning 🌱

## 📌 Project Overview  
This project recommends the most suitable crop to cultivate based on **soil and environmental conditions**.  
Agricultural productivity depends on factors like **Nitrogen, Phosphorus, Potassium (NPK) levels, temperature, humidity, pH, and rainfall**. Farmers often face challenges in deciding which crop will yield the best results under specific conditions.  

To solve this, I implemented a **KMeans Clustering-based Machine Learning model** that groups data points and recommends crops effectively.  
The system assists farmers in making **data-driven decisions**, ensuring **higher productivity, reduced losses, and sustainable farming practices**.  


## 🚀 Key Features
- ✅ Clustering-based model for crop recommendation  
- ✅ Data preprocessing & feature scaling using **StandardScaler**  
- ✅ **KMeans Clustering** for grouping crops based on soil & climate conditions  
- ✅ Evaluation using **Silhouette Score** for optimal clustering  
- ✅ Visualization of clusters and feature distributions  
- ✅ Model saving with **joblib** for deployment  
- ✅ Practical application for real-world agriculture  


## 🛠️ Tech Stack & Libraries Used

**Programming Language:**  
- Python  

**Machine Learning:**  
- Scikit-learn (KMeans, StandardScaler, silhouette_score)  

**Data Analysis & Preprocessing:**  
- Pandas  
- NumPy  

**Visualization:**  
- Matplotlib  
- Seaborn  

**Model Persistence:**  
- Joblib  


## 📂 Dataset
- **Source:** Crop Recommendation Dataset (Kaggle / Public Agriculture Data)  
- **Features:**  
  - Nitrogen (N)  
  - Phosphorus (P)  
  - Potassium (K)  
  - Temperature (°C)  
  - Humidity (%)  
  - pH  
  - Rainfall (mm)  
- **Target:** Recommended Crop  


## ⚙️ Project Workflow

1. **Data Collection & Exploration**  
   - Load dataset using Pandas  
   - Explore statistical properties & missing values  
   - Visualize feature distributions (pH, rainfall, NPK levels)  

2. **Data Preprocessing**  
   - Feature scaling using **StandardScaler**  
   - Normalize data for better clustering performance  

3. **Model Building**  
   - Applied **KMeans Clustering**  
   - Determined optimal number of clusters using **Silhouette Score**  

4. **Model Training & Evaluation**  
   - Trained clustering model on preprocessed data  
   - Evaluated clusters with silhouette score  

5. **Model Saving**  
   - Saved trained model using **joblib** for deployment  


## 📊 Model Performance
- Achieved **high silhouette score**, indicating well-defined clusters  
- Correctly grouped crops based on soil composition & environmental factors  
- Provided **reliable recommendations** for suitable crops under given conditions  


## 📌 Key Enhancements
-  Applied **feature scaling** for consistent clustering  
-  Used **Silhouette Score** to ensure optimal cluster quality  
-  Built an **interpretable model** for farmers & agriculture experts  
-  Stored model with **joblib** for future deployment  
-  Designed for **real-world applications** in agriculture  


## 📷 Visualizations
- Distribution plots of NPK, rainfall, temperature, humidity  
- Correlation heatmap of features  
- Cluster visualization using PCA / 2D projections  
- Crop distribution across different clusters


## 📈 Future Improvements

- Integrate with real-time weather APIs for dynamic recommendations
- Extend to recommend fertilizers along with crops
- Explore hybrid ML + Deep Learning approaches for higher accuracy
- Build a mobile app version for accessibility in rural areas


## 🏆 Key Learnings

- Hands-on experience in unsupervised ML (clustering)
- Expertise in feature scaling & preprocessing
- Learned clustering evaluation with silhouette score
- Understood practical ML applications in agriculture
- Designed a model ready for deployment & real-world use
