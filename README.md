# 🔢 MNIST Digit Classifier

<div align="center">

![MNIST](https://img.shields.io/badge/MNIST-Dataset-blue?style=flat-square)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.16.1-orange?style=flat-square)
![Python](https://img.shields.io/badge/Python-3.9+-green?style=flat-square)
![Flask](https://img.shields.io/badge/Flask-3.0.0-lightgrey?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-brightgreen?style=flat-square)

**An intelligent handwritten digit recognition system built with Deep Learning and Flask**

[Features](#features) • [Quick Start](#quick-start) • [Usage](#usage) • [Architecture](#architecture) • [Contributing](#contributing)

</div>

---

## 🌟 Features

### 📊 **Powerful AI Engine**
- **98%+ Accuracy** on MNIST test dataset
- Deep Neural Network with BatchNormalization and Dropout
- Real-time digit prediction with confidence scores
- Intelligent preprocessing for various image formats

### 🎨 **Beautiful User Interface**
- Modern, responsive web interface
- Gradient designs and smooth animations
- Real-time image preview
- Interactive probability charts
- Mobile-friendly design

### 🚀 **Easy to Use**
- Drag-and-drop image upload
- Instant predictions
- Confidence visualization
- Probability distribution charts
- Clean, intuitive design

### 📈 **Production Ready**
- REST API endpoints
- Error handling and validation
- File size limitations
- CORS support for cross-origin requests
- Docker-ready deployment

---

## 🎯 What Is MNIST?

**MNIST** (Modified National Institute of Standards and Technology) is a classic dataset in machine learning containing **70,000 images** of handwritten digits (0-9). Each image is:
- **28×28 pixels** in grayscale
- **Normalized** and **centered**
- **Labeled** with the correct digit (0-9)

This project uses a deep neural network trained on 60,000 samples to achieve state-of-the-art accuracy!

---

## ⚡ Quick Start

### Prerequisites
- Python 3.9 or higher
- pip package manager
- Virtual environment (recommended)

### Installation (5 Minutes)

**1. Clone or Download the Project**
```bash
git clone https://github.com/yourusername/mnist-classifier.git
cd mnist_classifier
```

**2. Create Virtual Environment**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

**3. Install Dependencies**
```bash
pip install -r requirements.txt
```

**4. Run the Application**
```bash
python app.py
```

**5. Open in Browser**
```
🌐 Visit: http://localhost:5000
```

That's it! 🎉 The application is now running locally.

---

## 📁 Project Structure

```
mnist_classifier/
├── 📄 app.py                 # Flask backend server
├── 📄 requirements.txt        # Python dependencies
├── 📄 mnist_model.h5         # Pre-trained model
├── 📁 templates/
│   └── 📄 index.html         # Web interface
├── 📁 uploads/               # Uploaded images
└── 📄 README.md              # This file
```

---

## 🚀 Usage Guide

### Step 1: Upload an Image
1. Click **"📁 Choose Image"** button
2. Select a handwritten digit image (PNG, JPG, JPEG, GIF, BMP)
3. Image preview appears automatically

### Step 2: Click Predict
1. Click **"Predict Digit"** button
2. Wait for the model to process (usually < 1 second)
3. Results appear instantly

### Step 3: View Results
- **Large digit display** - Your predicted number
- **Confidence score** - How confident is the model (0-100%)
- **Probability chart** - Distribution across all digits (0-9)
- **Statistics** - Top prediction and confidence metrics

### Tips for Best Results
✅ Use **clear, high-contrast images**  
✅ Ensure digit is **centered** in image  
✅ Use **good lighting** when taking photos  
✅ Draw or write **bold strokes**  
✅ Avoid **blurry or rotated** images  

---

## 🏗️ Architecture

### Deep Neural Network Model

```
Input (784 pixels)
     ↓
Dense Layer (256) + ReLU
     ↓
BatchNormalization
     ↓
Dropout (0.3)
     ↓
Dense Layer (128) + ReLU
     ↓
BatchNormalization
     ↓
Dropout (0.3)
     ↓
Dense Layer (64) + ReLU
     ↓
Dropout (0.2)
     ↓
Output Layer (10) + Softmax
     ↓
Prediction (0-9)
```

### Model Specifications
| Parameter | Value |
|-----------|-------|
| **Architecture** | 4-layer Dense Neural Network |
| **Input Size** | 784 (28×28 pixels) |
| **Hidden Units** | 256, 128, 64 |
| **Output Classes** | 10 (digits 0-9) |
| **Activation** | ReLU (hidden), Softmax (output) |
| **Regularization** | BatchNorm + Dropout |
| **Optimizer** | Adam (lr=0.001) |
| **Loss Function** | Sparse Categorical Crossentropy |
| **Accuracy** | **98.11%** on test set |

---

## 🔌 API Endpoints

### **GET** `/`
Returns the web interface
```
Response: HTML page
```

### **POST** `/predict`
Predicts digit from uploaded image
```
Request:
  Content-Type: multipart/form-data
  Body: file (image)

Response:
  {
    "predicted_digit": 5,
    "confidence": 95.32,
    "probabilities": {
      "0": 0.5, "1": 1.2, ..., "9": 95.32
    },
    "success": true
  }
```

### **GET** `/health`
Health check endpoint
```
Response:
  {
    "status": "healthy",
    "model_loaded": true
  }
```

---

## 💻 Technical Stack

### Backend
- **Framework:** Flask 3.0.0
- **ML Engine:** TensorFlow 2.16.1 + Keras
- **Image Processing:** Pillow 10.1.0
- **Data Science:** NumPy 1.26.4
- **Server:** Werkzeug 3.0.1

### Frontend
- **Language:** HTML5 + CSS3 + JavaScript
- **Charts:** Chart.js 3.9.1
- **Styling:** Gradient CSS + Animations
- **Responsive:** Mobile-first design

### Deployment
- **Local:** Flask development server
- **Production:** Gunicorn or Docker
- **Cross-origin:** Flask-CORS enabled

---

## 📊 Performance Metrics

### Training Results
```
Epoch 1:   Accuracy: 86.66%, Loss: 0.4421
Epoch 20:  Accuracy: 97.74%, Loss: 0.0747
Epoch 40:  Accuracy: 98.46%, Loss: 0.0505

Final Test Accuracy: 98.11% ✓
```

### Classification Report (Test Dataset)
| Digit | Precision | Recall | F1-Score |
|-------|-----------|--------|----------|
| 0     | 0.99      | 0.99   | 0.99     |
| 1     | 0.99      | 0.99   | 0.99     |
| 2     | 0.97      | 0.98   | 0.98     |
| 3     | 0.98      | 0.97   | 0.98     |
| 4     | 0.98      | 0.98   | 0.98     |
| 5     | 0.98      | 0.98   | 0.98     |
| 6     | 0.99      | 0.99   | 0.99     |
| 7     | 0.97      | 0.98   | 0.98     |
| 8     | 0.97      | 0.97   | 0.97     |
| 9     | 0.98      | 0.97   | 0.98     |

---

## 🔧 Configuration

### Change Port
Edit `app.py`:
```python
app.run(debug=True, host='127.0.0.1', port=8000)
```

### Enable Remote Access
```python
app.run(debug=True, host='0.0.0.0', port=5000)
```

### Increase Upload Size
```python
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
```

### Disable Debug Mode (Production)
```python
app.run(debug=False, host='0.0.0.0', port=5000)
```

---

## 🐛 Troubleshooting

### ❌ "Module not found: tensorflow"
```bash
pip install --upgrade tensorflow keras
```

### ❌ "mnist_model.h5 not found"
- Verify file exists in project root
- Check filename spelling (case-sensitive)
- Retrain and save the model

### ❌ "Address already in use"
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# macOS/Linux
lsof -i :5000
kill -9 <PID>
```

### ❌ "predictions are inaccurate"
- Use **clear, high-contrast images**
- Ensure **proper centering**
- Try **different writing styles**
- Check **image quality and lighting**

---

## 🚀 Deployment

### Local Development
```bash
python app.py
```

### Using Gunicorn (Production)
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Docker Deployment
```bash
# Build image
docker build -t mnist-classifier .

# Run container
docker run -p 5000:5000 mnist-classifier
```

### Cloud Deployment Options
- **Heroku:** `git push heroku main`
- **AWS:** EC2 + Elastic Beanstalk
- **Google Cloud:** Cloud Run or App Engine
- **Azure:** App Service
- **DigitalOcean:** App Platform

---

## 📚 Learning Resources

- [MNIST Dataset](http://yann.lecun.com/exdb/mnist/)
- [TensorFlow Documentation](https://www.tensorflow.org/)
- [Flask Guide](https://flask.palletsprojects.com/)
- [Deep Learning Fundamentals](https://deeplearning.ai/)
- [Kaggle MNIST Competitions](https://www.kaggle.com/competitions?search=mnist)

---

## 📝 Model Training Details

### Dataset
- **Training samples:** 60,000 images
- **Test samples:** 10,000 images
- **Image size:** 28×28 pixels
- **Classes:** 10 (digits 0-9)
- **Data split:** 80% train, 20% validation

### Training Configuration
```python
Batch Size: 32
Epochs: 40
Validation Split: 0.2
Learning Rate: 0.001
Optimizer: Adam
Loss: Sparse Categorical Crossentropy
Metrics: Accuracy
```

### Regularization Techniques
- **BatchNormalization:** Stabilizes training
- **Dropout:** Prevents overfitting (30-50%)
- **Learning Rate:** 0.001 (Adam default)
- **Early Stopping:** Monitor validation loss

---

## 🎓 How It Works

1. **Image Upload** 📤
   - User uploads handwritten digit image
   - Multiple formats supported (PNG, JPG, etc.)

2. **Preprocessing** 🔄
   - Convert to grayscale
   - Resize to 28×28 pixels
   - Normalize pixel values (0-1)
   - Flatten to 784-dimensional vector

3. **Neural Network Processing** 🧠
   - Input passes through 4 dense layers
   - ReLU activation functions extract features
   - Softmax provides probability distribution

4. **Prediction** 🎯
   - Argmax selects highest probability
   - Confidence score displayed
   - All probabilities shown in chart

5. **Results Display** 📊
   - Large digit visualization
   - Confidence percentage
   - Probability chart
   - Statistics boxes

---

## 🤝 Contributing

Contributions are welcome! Here's how to help:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/amazing-feature`)
3. **Commit** changes (`git commit -m 'Add amazing feature'`)
4. **Push** to branch (`git push origin feature/amazing-feature`)
5. **Open** a Pull Request

### Contribution Ideas
- 🎨 Improve UI/UX
- 🚀 Add new ML models
- 📱 Create mobile app
- 🔧 Add batch processing
- 📊 Implement model comparison
- 🌍 Support multiple languages

---

## 📄 License

This project is licensed under the **MIT License** - see the LICENSE file for details.

```
MIT License

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files...
```

---

## ⭐ Show Your Support

If this project helped you, please give it a ⭐ star on GitHub!

```
Don't forget to:
✨ Star the repository
🍴 Fork it
👀 Watch for updates
💬 Share feedback
```

---

## 📞 Support & Feedback

Have questions or suggestions? Let us know!

- 📧 **Email:** imranmustafa189@gmail.com
- 💬 **Issues:** [GitHub Issues](https://github.com/yourusername/mnist-classifier/issues)
- 📱 **Discussions:** [GitHub Discussions](https://github.com/yourusername/mnist-classifier/discussions)

---

## 🎯 Roadmap

### v1.0 (Current) ✅
- [x] Web interface
- [x] Digit classification
- [x] Confidence visualization
- [x] Local deployment

### v1.1 (Next)
- [ ] Batch image processing
- [ ] Model comparison
- [ ] Statistics dashboard
- [ ] User authentication

### v2.0 (Future)
- [ ] Mobile app
- [ ] Cloud deployment
- [ ] Multiple model support
- [ ] Real-time API

---

<div align="center">

### Made with ❤️ by [Imrna Mustafa]

**[⬆ back to top](#-mnist-digit-classifier)**

</div>