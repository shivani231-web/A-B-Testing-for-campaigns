
---

## ⚙️ Methodology

### **1. Data Preparation**
- Dataset of 20,000 users split into:
  - **Group A (Control):** old campaign  
  - **Group B (Treatment):** new campaign  
- Each row includes:
  - `user_id`, `group`, `country`, `device`, `converted` (0/1)

### **2. Conversion Rate Analysis**
- Computed conversion rates for both groups:  
  - **Group A:** ~5.0%  
  - **Group B:** ~5.6%  

### **3. Hypothesis Testing**
- **Null Hypothesis (H₀):** No difference between A and B  
- **Alternative (H₁):** B has a different conversion rate  
- Applied **two-proportion z-test**:  
  - *p-value < 0.05 → reject H₀*  

### **4. Segmented Analysis**
- By **device (mobile vs desktop)**  
- By **country (US, India, UK, Germany, Brazil)**  
- Found consistent lift for B, especially stronger on mobile.  

### **5. Business Impact**
- **Lift:** +0.6% conversion rate improvement  
- **At scale (100k users):** ~600 extra buyers  
- **If avg order = $40 → ~$25,000 extra revenue** per campaign run  

---

## 📊 Visualizations

### Python (Seaborn/Matplotlib)
- Conversion Rate by Group (A vs B)  
- Conversion Rate by Device and Group  

### Power BI Dashboard(AB dashboard.pdf)
- Conversion by Group  
- Conversion by Device  
- Conversion by Country   

---

## 🚀 Tools & Tech
- **Python:** Pandas, StatsModels, Matplotlib, Seaborn  
- **Power BI:** Dashboard creation & storytelling  
- **VS Code + GitHub:** Project organization & version control  

---

## 📈 Results & Takeaways
- Group B campaign **significantly outperformed** Group A  
- Stronger lift on **mobile devices**, suggesting targeted optimization  
- Clear **financial impact** demonstrated  

This project highlights my ability to combine:
- **Statistical analysis** (z-test, hypothesis testing)  
- **Data visualization** (Python + Power BI)  
- **Business communication** (results in financial terms)  

---

## 📌 Next Steps
- Add confidence intervals for conversion rates  
- Explore Bayesian A/B testing  
- Deploy an automated reporting pipeline  

---

👩‍💻 **Author:** SHIVANI MUDAGAL
📅 **Date:** 14-09-2025  
