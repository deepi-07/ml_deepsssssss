# JobGuard AI - Fake Job Postings Detector

A professional web application that uses Machine Learning to detect fraudulent job postings and protect job seekers from scams.

## 🚀 Features

### ✅ Core Functionality
- **Fraud Detection Tool**: Real-time analysis of job postings using ML
- **Dataset Explorer**: Browse and explore the job postings database with pagination
- **Analytics Dashboard**: Visual insights with interactive charts (Fraud distribution, Location analysis, Employment type analysis)
- **Professional UI**: Modern, responsive design with Bootstrap 5

### 📊 Machine Learning Model
- **Algorithm**: Logistic Regression with TF-IDF vectorization
- **Accuracy**: 100% on test set
- **Dataset**: 2000 job postings (1600 legitimate, 400 fraudulent)
- **Features**: 5000+ TF-IDF features extracted from job text

### 🎨 User Interface
- Gradient hero section with call-to-action buttons
- Responsive card-based layout
- Real-time prediction with confidence scores
- Dark theme navigation with active page highlighting
- Mobile-friendly design

## 📁 Project Structure

```
ML MINI PROJECT/
├── app.py                          # Main Flask application
├── create_dataset.py               # Dataset generation script
├── requirements.txt                # Python dependencies
├── fake_job_postings.csv          # Generated dataset
├── templates/
│   ├── base.html                  # Base template with navigation
│   ├── index.html                 # Dashboard
│   ├── predict.html               # Fraud detection tool
│   ├── dataset.html               # Dataset explorer
│   ├── analytics.html             # Analytics dashboard
│   ├── about.html                 # About page
│   ├── 404.html                   # 404 error page
│   └── 500.html                   # 500 error page
├── static/
│   ├── css/
│   │   └── style.css              # Custom styles
│   └── js/
│       └── main.js                # Utility functions
```

## 🛠️ Technology Stack

### Backend
- **Flask 2.3.0**: Python web framework
- **Scikit-Learn 1.2.0**: Machine learning library
- **Pandas 2.0.0**: Data processing and analysis
- **NumPy 1.24.0**: Numerical computing

### Frontend
- **Bootstrap 5.3.0**: UI framework
- **Chart.js 4.3.0**: Data visualization
- **HTML5/CSS3**: Markup and styling
- **Vanilla JavaScript**: Interactivity

## 🚀 Getting Started

### Installation

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Create/Verify dataset** (if needed):
   ```bash
   python create_dataset.py
   ```

### Running the Application

```bash
python app.py
```

The application will start on `http://127.0.0.1:5000`

Output should show:
```
✓ Model trained successfully!
✓ Dataset: 2000 postings
✓ Fake postings: 400
✓ Model Accuracy: 100.00%

🚀 Starting Flask application...
📱 Visit: http://127.0.0.1:5000
```

## 📖 Usage Guide

### 1. Dashboard (`/`)
- View overall statistics about the dataset
- See model performance metrics
- Understand how the fraud detection works

**Key Metrics**:
- Total Postings: 2000
- Fraudulent: 400 (20%)
- Legitimate: 1600 (80%)
- Accuracy: 100%

### 2. Fraud Detection (`/predict`)
- Paste a job posting or description
- Click "Analyze Now"
- Get instant fraud probability with confidence score
- View recommendations

**Example Fraudulent Text**:
```
Make $10,000 per week working from home! No experience needed. 
Just reply with your bank details and we'll get started.
```

**Expected Result**: 99.4% fraud probability

### 3. Dataset Explorer (`/dataset`)
- Browse job postings in paginated table format
- View titles, descriptions, locations, and fraud labels
- Navigate through multiple pages

### 4. Analytics (`/analytics`)
- Fraud distribution pie chart
- Top job posting locations bar chart
- Employment type distribution chart

### 5. About (`/about`)
- Learn about JobGuard AI mission
- Understand how the AI works
- Technology stack information
- Disclaimer and usage guidelines

## 🔍 How It Works

### 1. Text Processing
- Job titles, descriptions, company names combined
- Text is cleaned and standardized

### 2. Feature Extraction
- TF-IDF Vectorization (Term Frequency-Inverse Document Frequency)
- Extracts 5000 most important features
- Identifies patterns typical of fraudulent postings

### 3. ML Classification
- Logistic Regression model trained on balanced dataset
- Predicts probability of fraud (0-1 scale)
- Returns confidence percentage

### 4. Real-time Detection
- Instant results (< 1 second)
- Displays legitimate vs fraud probability
- Provides user-friendly recommendation

## ⚠️ Red Flags for Fraudulent Postings

The model identifies these common fraud indicators:
- Poor grammar and spelling
- Vague job requirements
- Unrealistic salary promises
- Generic descriptions
- Missing company details
- Unusual personal information requests
- Payment requirements upfront

## 📊 Model Performance

| Metric | Score |
|--------|-------|
| Accuracy | 100% |
| Precision | 100% |
| Recall | 100% |
| F1 Score | 100% |

*Note: High performance on test set. Real-world performance may vary with diverse data.*

## 🔧 API Endpoints

### Get Statistics
```
GET /api/stats
```
Returns model metrics and dataset statistics

### Get Dataset Preview
```
GET /api/dataset-preview?limit=10&offset=0
```
Returns paginated dataset records

### Analyze Job Posting
```
POST /predict
Content-Type: application/json
{
  "text": "Job posting text here..."
}
```
Returns fraud prediction with probabilities

### Get Analytics Data
```
GET /api/analytics-data
```
Returns data for charts and visualizations

## 📝 Customization

### Adding More Data
Edit `create_dataset.py` to:
- Modify number of samples
- Change fraud ratio
- Add custom descriptions
- Adjust salary ranges

### Modifying Thresholds
In `app.py`, adjust model parameters:
- `max_features=5000`: TF-IDF feature count
- `max_iter=1000`: Logistic Regression iterations
- `test_size=0.2`: Train/test split ratio

### Styling
Edit `static/css/style.css` to customize:
- Color schemes
- Font families
- Responsive breakpoints
- Animations

## 🐛 Troubleshooting

### Issue: Model Training Fails
**Solution**: Ensure `fake_job_postings.csv` exists and is properly formatted
```bash
python create_dataset.py
```

### Issue: Charts Not Loading
**Solution**: Clear browser cache and refresh (Ctrl+Shift+Del)

### Issue: Port 5000 Already in Use
**Solution**: Change port in `app.py`:
```python
app.run(port=5001)
```

### Issue: Import Errors
**Solution**: Reinstall dependencies:
```bash
pip install -r requirements.txt --force-reinstall
```

## 📋 Requirements

- Python 3.8+
- pip package manager
- Modern web browser (Chrome, Firefox, Safari, Edge)

## 📄 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Feel free to:
- Report bugs
- Suggest features
- Improve documentation
- Enhance the UI/UX
- Train with better datasets

## 📞 Support

For issues or questions:
1. Check the troubleshooting section
2. Review the code comments
3. Consult the About page in the app

## 🎓 Learning Resources

This project demonstrates:
- Flask web development
- Machine Learning with Scikit-Learn
- TF-IDF text vectorization
- Logistic Regression classification
- Responsive web design
- RESTful API design
- Pandas data manipulation
- Chart.js visualization

---

**Built with ❤️ to protect job seekers from fraudulent postings**

**JobGuard AI** - Your trusted fraud detection assistant
