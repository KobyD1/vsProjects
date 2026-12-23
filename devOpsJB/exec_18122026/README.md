# My Python Project

A Python-based application designed to run in a Linux environment,
with support for Windows Subsystem for Linux (WSL).

## Description

This project is developed using Python 3 and runs on Linux systems.

Windows users can execute the project using WSL 2 with Ubuntu.

## Open issues 
1. case of user with spaces is not supported 
2. slow response in case of files in size above 100Mbit 


## Features

- Linux-based execution
- WSL 2 support
- Python 3
- Command-line interface
- Modular project structure
- Dependency management using pip

## System Requirements


One of the following environments is required:

- Ubuntu 22.04 or later
- Windows 10 or Windows 11 with WSL 2 and Ubuntu

### Software Requirements

- Python 3.10 or higher
- pip
- Git

### Windows Requirements

Windows users must install WSL 2 by:

Open PowerShell as Administrator and execute:

wsl --install

This command installs WSL and the default Ubuntu distribution.

Restart Windows if prompted.





## Installation



### 1. Clone the Repository

git clone https://github.com/yourusername/my-python-project.git


### 2. Install Python Dependencies

python -m pip install -r requirements.txt

### 3. Running Application 


Run the application by :TBD

## Running Tests

Execute unit tests:

python -m unittest discover -s tests


## Troubleshooting

### WSL 

Open PowerShell as Administrator:

wsl --install

checking WSL status by 
wsl --status

### Python 

Check the Python installation:

python3 --version

### pip Not Found

Install pip:

sudo apt install python3-pip






## License

This project is open source .

## Author

Your Name

GitHub: https://github.com/yourusername