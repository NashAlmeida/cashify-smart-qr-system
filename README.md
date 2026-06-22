# Cashify Smart QR Product Information System

## Overview

The Cashify Smart QR Product Information System is a retail technology solution designed to improve the in-store smartphone buying experience at Cashify stores.

Customers can scan a QR code attached to a smartphone and instantly access detailed information about the device, reducing dependency on store staff and improving transparency.

This project was inspired by mystery audits conducted at Cashify stores in Mumbai (Parel, Andheri, and Borivali) during the Cashify Internship Program.

---

## Problem Statement

Customers frequently ask questions about:

- Smartphone specifications
- Processor details
- RAM and storage
- Battery health
- Warranty status
- 5G support
- eSIM support
- Device condition

Store staff handle many devices daily and cannot always remember every technical specification.

This can lead to:

- Longer customer interactions
- Delayed purchase decisions
- Information inconsistency
- Reduced customer confidence

---

## Solution

Each smartphone is assigned a unique code and QR code.

Example:

CF001

When a customer scans the QR code or enters the device code, a product information page displays:

- Device specifications
- Processor
- RAM
- Storage
- Battery information
- 5G support
- eSIM support
- Warranty details
- Battery health
- Device condition

---

## Features

### Current Features

- QR-based product lookup
- Smartphone information page
- Device condition display
- Battery health display
- Warranty information
- Cashify-themed user interface
- Mobile responsive design
- Flask backend
- JSON database

### Planned Features

- Product images
- Similar phone recommendations
- Device comparison tool
- AI-powered shopping assistant
- Google Sheets inventory integration
- Admin dashboard

---

## Technology Stack

### Backend

- Python
- Flask
- Gunicorn

### Frontend

- HTML
- CSS
- JavaScript

### Hosting

- Oracle Cloud VM
- Nginx
- Custom Domain

### Database

- JSON (Prototype Version)

---

## Project Structure

```text
cashify-qr/
│
├── app.py
├── phones.json
├── README.md
├── templates/
│   └── index.html
│
├── static/
│   └── images/
│
└── venv/
```

---

## Running Locally

Activate virtual environment:

```bash
source venv/bin/activate
```

Start the application:

```bash
python app.py
```

Or using Gunicorn:

```bash
gunicorn -w 2 -b 0.0.0.0:5000 app:app
```

---

## Example Device Codes

| Code | Device |
|--------|--------|
| CF001 | Samsung Galaxy A35 5G |
| CF002 | Apple iPhone 13 |

---

## Business Benefits

- Improved customer transparency
- Faster purchase decisions
- Reduced dependence on staff memory
- Better customer experience
- Increased trust in refurbished devices

---

## Future Scope

- Real-time inventory integration
- AI chatbot for product recommendations
- Automated comparison engine
- QR analytics dashboard
- Integration with Cashify inventory systems

---

## Internship Innovation Project

Developed as part of the Cashify Internship Program.

Project Title:

**Cashify Smart QR Product Information System**

Author:

**Nash Norbert Almeida**

Computer Engineering Student

Mumbai, India
