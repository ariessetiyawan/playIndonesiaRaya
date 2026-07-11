# ▶️ Play Indonesia Raya
Playing the national anthem of Indonesia at the specified time.

## 🚀 Getting Started
### Prerequisites
+ Python 3.10+<br/>
+ git

### 1. Clone the Repository (Optional)
```
git clone https://github.com/ariessetiyawan/playIndonesiaRaya.git
cd playIndonesiaRaya
```
### 2. Set Up the Environment (Optional)
```
Create a virtual environment and install the required packages.
```
+ ### Create a virtual environment
  ```
  python3 -m venv venv
  ```
+ ### Activate it
  ```
  source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
  ```
# Install dependencies
```
pip install -r requirements.txt
```
## Command Line
```
# Auto parameter file music "audio.mp3", run at "10:00"
python playindoraya.py

# Custom parameter file music "audio.mp3", direct run
python playindoraya.py audio.mp3 now

# Custom parameter file music "audio.mp3", run at "08:00"
python playindoraya.py audio.mp3 08:00
```

## OS Windows
+ ### Auto Run
  ```
  1. shell:startup
  2. type shell:startup
  3. create shortcut for playindoraya.py
  ```
