# Cloud Nutrition Explorer

## Project Overview

Cloud Nutrition Explorer is a Python command-line application that allows users to search, filter, and calculate nutritional information using a PostgreSQL database hosted on Microsoft Azure.

I developed this project to gain hands-on experience in cloud infrastructure, database management, Linux, networking, and Python programming.

## Features

- Search foods by name
- Find high-protein foods
- Find low-calorie foods
- Calculate nutrition based on serving size
- View database statistics
- Validate user input

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Command-line application |
| PostgreSQL | Database management |
| Microsoft Azure | Cloud infrastructure |
| Ubuntu Linux | Cloud server operating system |
| SSH | Secure remote access and port forwarding |
| Azure NSG | Network access control |
| Pandas | Data cleaning and preparation |
| Psycopg | Python database connectivity |
| Git | Version control |

## System Architecture

```mermaid
flowchart TD
    A[Local Mac - Python CLI] --> B[Local Port 15432]
    B -->|Encrypted SSH Tunnel| C[Azure Network Security Group - Port 22]
    C --> D[Azure Virtual Machine - Ubuntu]
    D --> E[PostgreSQL - Port 5432]
    E --> F[Nutrition Database - 8790 Records]
```

The Python application runs locally and connects to the PostgreSQL database hosted on an Azure virtual machine through an SSH tunnel.

## Dataset

The project uses nutritional data from the USDA National Nutrient Database for Standard Reference.

- Total records: 8,790
- Nutritional values are based on 100 grams.
- Food IDs are preserved as unique identifiers.
- Missing optional nutrient values are preserved as NULL.

The original dataset was cleaned and converted into CSV format using Python and Pandas before being imported into PostgreSQL.

## Security

- SSH key-based authentication
- Encrypted SSH tunneling
- Restricted inbound SSH access using Azure NSG
- No public inbound rule for PostgreSQL port 5432
- Separate application database account
- Database credentials managed through environment variables
- Sensitive files excluded from Git using .gitignore

## Testing

The application was tested against the cloud-hosted PostgreSQL database.

| Test | Result |
|---|---|
| Remote database connection | Passed |
| Database record count | 8,790 records |
| Food name search | Passed |
| High-protein food filtering | Passed |
| Low-calorie food filtering | Passed |
| Serving size calculation | Passed |

## What I Learned

Through this project, I gained practical experience in:

- Creating and managing PostgreSQL databases
- Preparing and importing real-world datasets
- Connecting Python applications to databases
- Deploying a database on an Azure virtual machine
- Working with Ubuntu Linux and terminal commands
- Configuring network security rules
- Establishing secure database connections through SSH tunneling
- Managing source code with Git

## Future Improvements

- Automated database backups
- Application logging and monitoring
- Automated deployment scripts
- Improved error handling and automated testing
