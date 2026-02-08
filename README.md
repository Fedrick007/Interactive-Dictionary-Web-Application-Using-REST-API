# Interactive Dictionary Web App Using RESTAPI

A simple web-based dictionary application built using Python and Flask that uses a public REST API to fetch and display English word meanings and parts of speech in real time.

## Features
- Search English words
- Fetch data using HTTP GET requests
- Display multiple meanings and parts of speech
- Clean UI with error handling
- REST API integration

## Tech Stack
Python 3, Flask, HTML, CSS, Free Dictionary API

## Project Structure
```
dictionary-api-project/
├── app.py
├── requirements.txt
├── static/style.css
├── templates/index.html
└── README.md
```
## How to Run
```
git clone https://github.com/Fedrick007/Interactive-Dictionary-Web-Application-Using-REST-API.git 
cd Interactive-Dictionary-Web-Application-Using-REST-API
pip install -r requirements.txt  
python main.py  
```
Open http://127.0.0.1:5000 in your browser.

## How It Works
The user enters a word, the app sends an HTTP GET request to the Dictionary REST API, parses the JSON response, and dynamically displays the meanings and parts of speech.

## Author
Fedrick Samuel | Aspiring Software Developer | Python | Web Development

## Support
Star ⭐ the repository if you find it useful
