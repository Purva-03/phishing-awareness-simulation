
# Phishing Awareness and Fraudulent Checkout Simulation

## Project Overview

This project is a Flask-based web application that demonstrates how fraudulent checkout pages can imitate legitimate online shopping and payment interfaces.

The application displays a simulated iPhone checkout page with product information and a payment form. It demonstrates how deceptive website designs can encourage users to enter sensitive payment information.

The project is intended for cybersecurity awareness and educational purposes.

## Features

- Simulated online shopping checkout page.
- Product information and pricing display.
- HTML and CSS-based checkout interface.
- Flask backend for handling form submissions.
- Pandas for handling tabular data.
- Excel file generation using Pandas.
- Demonstration of common phishing techniques.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| HTML | Web page structure |
| CSS | User interface styling |
| Pandas | Data handling |
| OpenPyXL | Excel file support |

**##Project Interface**
<img width="1785" height="852" alt="image" src="https://github.com/user-attachments/assets/69bb80b3-748f-480f-b971-9b6ad0fd0cfc" />
<img width="1562" height="842" alt="image" src="https://github.com/user-attachments/assets/a3421a64-82a8-43ab-983c-22d274077b16" />
<img width="1821" height="595" alt="image" src="https://github.com/user-attachments/assets/96f32e90-64e8-4e41-a1b7-2d4a1497dafd" />


## Project Structure

```text
phishing-awareness-simulation/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── screenshots/
    └── checkout-page.png
```

## How It Works

1. The Flask application starts a local web server.
2. The homepage displays a simulated online checkout page.
3. The page presents product details and a payment form.
4. Flask handles form submissions through the `/submit` route.
5. Pandas is used to create a tabular representation of submitted form data.
6. The original implementation exports the data into an Excel file.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Purva-03/phishing-awareness-simulation.git
```

### 2. Navigate to the project directory

```bash
cd phishing-awareness-simulation
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

For Windows:

```powershell
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python main.py
```

Open the local address displayed in the terminal in your browser.

## Cybersecurity Learning Outcomes

- Understanding phishing and fraudulent checkout interfaces.
- Learning how deceptive websites imitate legitimate services.
- Developing web applications using Flask.
- Understanding frontend and backend integration.
- Exploring form handling and data processing with Python.
- Recognizing the importance of protecting sensitive payment information.

## Security and Ethical Disclaimer

This project is intended strictly for educational and cybersecurity awareness purposes.

- Do not enter real credit card details or personal information.
- Do not deploy the original payment-collection implementation publicly.
- Do not use this application to deceive, impersonate or collect information from others.
- Any demonstration should use dummy inputs only.
- Sensitive payment information must never be stored in plain text or exported to spreadsheets.

The original implementation includes payment-form fields and Excel data export. It must be modified to remove sensitive-data collection before public demonstration.

## Author

**Purva Thakur**

- GitHub: https://github.com/Purva-03
- LinkedIn: https://www.linkedin.com/in/purva-thakur315/

---

**Project Category:** Cybersecurity / Web Development

**Purpose:** Educational Phishing Awareness Simulation
