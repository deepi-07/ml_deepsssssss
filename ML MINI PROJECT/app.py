import os
import pickle
import pandas as pd
import numpy as np
from flask import Flask, render_template, request, jsonify, send_file
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
import io
import json
from datetime import datetime

app = Flask(__name__, template_folder='templates', static_folder='static')
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024

# Global variables for model and vectorizer
model = None
vectorizer = None
df_dataset = None
metrics_data = None

def load_and_train_model():
    """Load dataset and train ML model"""
    global model, vectorizer, df_dataset, metrics_data
    
    try:
        # Load dataset
        df_dataset = pd.read_csv('fake_job_postings.csv')
        
        # Data preprocessing - combine text columns
        df_dataset['text'] = (df_dataset['title'].fillna('') + " " + 
                             df_dataset['description'].fillna('') + " " +
                             df_dataset['company'].fillna('') + " " +
                             df_dataset['employment_type'].fillna(''))
        
        data = df_dataset[['text', 'fraudulent']].dropna()
        
        X = data['text']
        y = data['fraudulent']
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # TF-IDF Vectorizer
        vectorizer = TfidfVectorizer(stop_words='english', max_features=5000)
        X_train_vec = vectorizer.fit_transform(X_train)
        X_test_vec = vectorizer.transform(X_test)
        
        # Train Logistic Regression model
        model = LogisticRegression(max_iter=1000, random_state=42)
        model.fit(X_train_vec, y_train)
        
        # Get predictions and metrics
        y_pred = model.predict(X_test_vec)
        
        metrics_data = {
            'accuracy': float(accuracy_score(y_test, y_pred)),
            'precision': float(precision_score(y_test, y_pred)),
            'recall': float(recall_score(y_test, y_pred)),
            'f1': float(f1_score(y_test, y_pred)),
            'total_postings': len(df_dataset),
            'fake_postings': int(df_dataset['fraudulent'].sum()),
            'legitimate_postings': int(len(df_dataset) - df_dataset['fraudulent'].sum())
        }
        
        return True
    except Exception as e:
        print(f"Error training model: {str(e)}")
        return False

@app.route('/')
def home():
    """Home page with dashboard"""
    if metrics_data:
        return render_template('index.html', metrics=metrics_data)
    return render_template('index.html', metrics={})

@app.route('/api/stats')
def get_stats():
    """API endpoint for statistics"""
    if metrics_data:
        return jsonify(metrics_data)
    return jsonify({})

@app.route('/api/dataset-preview')
def dataset_preview():
    """API endpoint for dataset preview"""
    global df_dataset
    
    try:
        limit = request.args.get('limit', 10, type=int)
        offset = request.args.get('offset', 0, type=int)
        
        preview = df_dataset.iloc[offset:offset+limit].to_dict(orient='records')
        
        # Clean data for JSON serialization
        for record in preview:
            for key, value in record.items():
                if pd.isna(value):
                    record[key] = 'N/A'
        
        return jsonify({
            'data': preview,
            'total': len(df_dataset),
            'limit': limit,
            'offset': offset
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/dataset')
def dataset():
    """Dataset explorer page"""
    return render_template('dataset.html')

@app.route('/predict', methods=['GET', 'POST'])
def predict():
    """Prediction page"""
    if request.method == 'POST':
        try:
            data = request.json
            text = data.get('text', '')
            
            if not text or model is None or vectorizer is None:
                return jsonify({'error': 'Invalid input or model not loaded'}), 400
            
            # Vectorize and predict
            text_vec = vectorizer.transform([text])
            prediction = model.predict(text_vec)[0]
            probability = model.predict_proba(text_vec)[0]
            
            return jsonify({
                'prediction': int(prediction),
                'is_fake': bool(prediction),
                'confidence': float(max(probability) * 100),
                'legitimate_prob': float(probability[0] * 100),
                'fake_prob': float(probability[1] * 100)
            })
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    return render_template('predict.html')

@app.route('/analytics')
def analytics():
    """Analytics page"""
    return render_template('analytics.html')

@app.route('/api/analytics-data')
def analytics_data():
    """API endpoint for analytics data"""
    global df_dataset
    
    try:
        if df_dataset is None or df_dataset.empty:
            return jsonify({'error': 'Dataset not loaded'}), 500
        
        # Get fraud distribution
        fraud_dist = df_dataset['fraudulent'].value_counts().to_dict()
        
        # Get country distribution (if available)
        country_dist = {}
        if 'location' in df_dataset.columns:
            country_dist = df_dataset['location'].value_counts().head(10).to_dict()
        
        # Get job type distribution (if available)
        jobtype_dist = {}
        if 'employment_type' in df_dataset.columns:
            jobtype_dist = df_dataset['employment_type'].value_counts().head(10).to_dict()
        
        return jsonify({
            'fraud_distribution': fraud_dist,
            'country_distribution': country_dist,
            'job_type_distribution': jobtype_dist,
            'total_records': len(df_dataset)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/about')
def about():
    """About page"""
    return render_template('about.html')

@app.errorhandler(404)
def page_not_found(e):
    """Handle 404 errors"""
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(e):
    """Handle 500 errors"""
    return render_template('500.html'), 500

if __name__ == '__main__':
    # Load and train model on startup
    if load_and_train_model():
        print("✓ Model trained successfully!")
        print(f"✓ Dataset: {metrics_data['total_postings']} postings")
        print(f"✓ Fake postings: {metrics_data['fake_postings']}")
        print(f"✓ Model Accuracy: {metrics_data['accuracy']:.2%}")
        print("\n🚀 Starting Flask application...")
        print("📱 Visit: http://127.0.0.1:5000")
        app.run(debug=True, host='0.0.0.0', port=5000)
    else:
        print("❌ Failed to train model")
