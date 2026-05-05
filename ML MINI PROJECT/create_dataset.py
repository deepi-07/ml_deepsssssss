import pandas as pd
import numpy as np
import random

# Create realistic fake job postings dataset
np.random.seed(42)
random.seed(42)

job_titles = [
    "Senior Software Engineer", "Data Scientist", "Marketing Manager",
    "UX Designer", "DevOps Engineer", "Product Manager", "Sales Executive",
    "Financial Analyst", "HR Manager", "Account Executive", "Web Developer",
    "Business Analyst", "Graphic Designer", "Content Writer", "SEO Specialist"
]

companies = [
    "Tech Corp", "Global Solutions", "Digital Innovations", "Cloud Systems",
    "Data Analytics Inc", "Web Designs Ltd", "Marketing Pro", "Finance Plus",
    "HR Solutions", "Sales Force", "Dev Systems", "AI Research", "Crypto Mining",
    "Forex Trading", "Remote Jobs Hub"
]

locations = [
    "New York, NY", "San Francisco, CA", "Los Angeles, CA", "Chicago, IL",
    "Remote", "Boston, MA", "Seattle, WA", "Austin, TX", "Denver, CO",
    "Portland, OR", "Miami, FL", "Atlanta, GA", "Dallas, TX", "Houston, TX"
]

employment_types = [
    "Full-time", "Part-time", "Contract", "Temporary", "Internship"
]

# Generate legitimate descriptions
legit_descriptions = [
    "We are looking for an experienced software engineer with 5+ years of experience in Python and JavaScript. Must have strong problem-solving skills and experience with modern web frameworks. Competitive salary and benefits package.",
    "Join our data science team! We need someone with expertise in machine learning and data analysis. PhD or Masters in related field preferred. Work with Fortune 500 companies.",
    "Marketing Manager needed for our growing tech company. Experience with digital marketing, SEO, and social media required. Lead a team of 5 marketing professionals.",
    "UX Designer wanted for innovative startup. Must have portfolio of previous projects. Experience with Figma and user research methodology essential.",
    "Senior DevOps Engineer to manage our cloud infrastructure on AWS. Experience with Kubernetes, Docker, and CI/CD pipelines required. 10+ years of experience preferred."
]

# Generate fraudulent descriptions
fraud_descriptions = [
    "Earn $10,000 per week working from home! No experience needed. Just reply with your bank details and we'll get started. Limited spots available!",
    "Make money fast! Work from anywhere. Send $500 to verify your account and start earning $5000/day. Act now!",
    "Join our exciting opportunity! Send us $100 and we'll send you thousands. Guaranteed! This is not a scam.",
    "Work from home and earn big money! All you need to do is recruit 5 people and you get $1000 per person. Great passive income!",
    "We need YOUR help! Reply with personal info including SSN and we'll process your application. Salary negotiable. URGENT!"
]

# Create dataset
n_samples = 2000
n_fraud = 400
n_legit = n_samples - n_fraud

data = []

# Add legitimate postings
for i in range(n_legit):
    data.append({
        'title': random.choice(job_titles),
        'description': random.choice(legit_descriptions),
        'company': random.choice(companies),
        'location': random.choice(locations),
        'employment_type': random.choice(employment_types),
        'salary_range': f"${random.randint(50000, 250000)}-${random.randint(250000, 500000)}",
        'required_experience': f"{random.randint(1, 10)} years",
        'fraudulent': 0
    })

# Add fraudulent postings
for i in range(n_fraud):
    data.append({
        'title': random.choice(job_titles),
        'description': random.choice(fraud_descriptions),
        'company': random.choice(companies),
        'location': random.choice(locations),
        'employment_type': random.choice(employment_types),
        'salary_range': f"${random.randint(50000, 250000)}-${random.randint(250000, 500000)}",
        'required_experience': f"{random.randint(1, 10)} years",
        'fraudulent': 1
    })

# Shuffle the data
random.shuffle(data)

# Create DataFrame and save
df = pd.DataFrame(data)
df.to_csv('fake_job_postings.csv', index=False)

print(f"✓ Dataset created successfully!")
print(f"  Total: {len(df)} postings")
print(f"  Legitimate: {(df['fraudulent'] == 0).sum()}")
print(f"  Fraudulent: {(df['fraudulent'] == 1).sum()}")
print(f"\nDataset columns: {df.columns.tolist()}")
print(f"\nFirst row:")
print(df.iloc[0])
