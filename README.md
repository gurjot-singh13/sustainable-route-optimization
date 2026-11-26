# Sustainable Route & Delivery Optimization System

A Python-based last-mile delivery route optimization application that compares a capacity-aware Nearest Neighbor heuristic with Google OR-Tools' Capacitated Vehicle Routing Problem (CVRP) solver.

## Project Overview

The application helps optimize delivery routes for a fleet of vehicles while respecting vehicle capacity constraints. It also compares the baseline and optimized routes and estimates potential fuel and CO₂ savings.

### Key Features

- Upload delivery datasets in CSV format.
- Validate customer locations and delivery demands.
- Configure the number of vehicles and vehicle capacity.
- Configure depot coordinates.
- Generate a distance matrix using the Haversine formula.
- Calculate baseline routes using a Nearest Neighbor heuristic.
- Optimize routes using Google OR-Tools CVRP.
- Compare baseline and optimized route distances.
- Estimate fuel consumption and CO₂ emissions.
- Visualize optimized and baseline routes on interactive maps.
- Export optimized routes and algorithm comparison results as CSV files.

## Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Google OR-Tools
- Folium
- Streamlit-Folium
- Plotly

## Project Structure

```text
sustainable-route-optimization/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── src/
│   ├── __init__.py
│   ├── distance.py
│   ├── data_processor.py
│   ├── baseline.py
│   ├── optimizer.py
│   ├── metrics.py
│   └── visualization.py
│
├── data/
│   └── sample_deliveries.csv
│
├── test_checkpoint1.py
├── test_checkpoint2.py
└── test_checkpoint3.py
```

## Prerequisites

- Python 3.13.7 (the version used during development)
- Visual Studio Code
- Git (if cloning the repository)
- Internet connection for installing dependencies

## Installation and Setup

### Step 1: Download the project

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Alternatively, download the repository as a ZIP file from GitHub and extract it.

### Step 2: Open the project in VS Code

Open the extracted project folder in Visual Studio Code.

Open the integrated terminal:

**Terminal → New Terminal**

Make sure the terminal is inside the project root directory.

### Step 3: Create a virtual environment

Windows PowerShell:

```powershell
python -m venv venv
```

Activate it:

```powershell
.\venv\Scripts\Activate.ps1
```

If using Command Prompt instead:

```cmd
venv\Scripts\activate
```

macOS/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 4: Install dependencies

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

Install project dependencies:

```bash
pip install -r requirements.txt
```

### Step 5: Run the application

From the project root directory, execute:

```bash
streamlit run app.py
```

The application should open in your default browser.

If it does not open automatically, visit:

```text
http://localhost:8501
```

## Dataset Format

The application accepts CSV files containing the following required columns:

| Column | Description |
|---|---|
| customer_id | Unique customer identifier |
| latitude | Customer latitude in decimal degrees |
| longitude | Customer longitude in decimal degrees |
| demand | Delivery demand for the customer |

Example:

```csv
customer_id,latitude,longitude,demand
C1,28.5355,77.3910,2
C2,28.4595,77.0266,3
C3,28.4089,77.3170,4
```

A sample synthetic dataset is included in the `data/` directory.

The depot is configured separately in the application and should not be included as a customer row.

## Algorithms

### 1. Nearest Neighbor

A capacity-aware heuristic that selects the nearest feasible unvisited customer for each vehicle.

### 2. Google OR-Tools CVRP

Uses Google's Operations Research Tools to solve the Capacitated Vehicle Routing Problem, subject to vehicle capacity constraints.

## Sustainability Analysis

The application estimates fuel consumption and CO₂ emissions using configurable assumptions.

Default assumptions:

- Fuel consumption: 8 litres per 100 km
- CO₂ emission factor: 2.31 kg per litre of fuel

These are illustrative assumptions. The application uses straight-line Haversine distances, not actual road distances or measured vehicle emissions.

## Running Tests

Run the checkpoint tests from the project root:

```bash
python test_checkpoint1.py
python test_checkpoint2.py
python test_checkpoint3.py
```

## Important Notes and Limitations

- Distances are calculated using the Haversine formula and represent straight-line geographic distances.
- The application does not currently account for road networks, live traffic, delivery time windows, or real-time vehicle tracking.
- Fuel and CO₂ values are estimates based on configurable assumptions.
- The included sample dataset is synthetic and intended for demonstration and testing.

## Author

Developed as an academic project focused on sustainable last-mile delivery optimization, vehicle routing, operations research, and comparative algorithm analysis.
