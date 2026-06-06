# 🚀 Intelligent Route Planner Using Graph Algorithms

An industry-oriented Data Structures & Algorithms project that computes optimal routes using Graph Algorithms such as BFS, DFS, Dijkstra, and A* Search. The system models a road network as a weighted graph and provides shortest, fastest, cheapest, and eco-friendly route recommendations through an interactive dashboard with route analytics, graph visualization, traffic simulation, and CSV-based dynamic road network uploads.

---

# 📌 Project Overview

The Intelligent Route Planner is a Graph Algorithm based route optimization system designed to find the most efficient path between two locations.

The project simulates how modern navigation and logistics platforms such as Google Maps, Uber, Ola, Swiggy, Zomato, Amazon Logistics, DHL, and UPS compute optimized routes using graph theory and shortest path algorithms.

The system allows users to:

* Upload custom road network datasets
* Generate graph structures dynamically
* Compute optimal routes
* Compare routing strategies
* Analyze route performance
* Visualize graph networks interactively

This project demonstrates real-world applications of Data Structures and Algorithms while providing an attractive dashboard for route planning and analytics.

---

# 🎯 Problem Statement

Finding the best route between two locations is a challenging optimization problem when factors such as distance, travel time, traffic conditions, and cost must be considered.

The objective of this project is to build an intelligent route planning system that:

* Models road networks as weighted graphs
* Computes shortest paths efficiently
* Supports multiple route optimization strategies
* Handles dynamic road network inputs
* Provides route analytics and visual insights
* Demonstrates industry-relevant graph algorithms

---

# 🌍 Real-World Applications

* Google Maps Navigation
* Uber Ride Routing
* Ola Cab Dispatching
* Swiggy Delivery Optimization
* Zomato Delivery Routing
* Amazon Logistics
* DHL Route Planning
* UPS Transportation Systems
* Smart City Transportation
* Public Transit Networks

---

# 🧠 DSA Concepts Used

## Graphs

Road networks are represented as graphs where:

* Locations → Nodes (Vertices)
* Roads → Edges
* Distance / Time / Cost → Edge Weights

---

## Adjacency List

Used to store graph connections efficiently and reduce memory usage.

---

## BFS (Breadth First Search)

Traverses graph level-by-level and is useful for graph exploration and connectivity analysis.

---

## DFS (Depth First Search)

Traverses graph depth-first and helps analyze graph structure.

---

## Dijkstra's Algorithm

Computes the shortest path in weighted graphs using a Min Heap.

---

## A* Search Algorithm

An optimized shortest-path algorithm that uses heuristics to reduce search space.

---

## Priority Queue (Min Heap)

Efficiently processes the next node with minimum distance during route computation.

---

## Path Reconstruction

Reconstructs the optimal path from source to destination after shortest path computation.

---

# ⚙️ Features

### Route Planning

* Shortest Route
* Fastest Route
* Cheapest Route
* Eco-Friendly Route

### Graph Algorithms

* BFS Traversal
* DFS Traversal
* Dijkstra Algorithm
* A* Search Algorithm

### Dynamic Inputs

* Source Location Selection
* Destination Location Selection
* Route Mode Selection
* Algorithm Selection
* CSV Road Network Upload

### Route Analytics

* Route Mode Comparison
* Algorithm Statistics
* Distance Analysis
* ETA Analysis
* Cost Analysis
* Traffic Impact Analysis

### Reports

* Route Summary
* Distance Calculation
* ETA Calculation
* Cost Calculation
* Nodes Explored
* Execution Time
* BFS Output
* DFS Output

### Visualization

* Interactive Graph Visualization
* Optimal Route Highlighting
* Dynamic Dataset Rendering

### Dashboard

* Premium Modern UI
* Sidebar Navigation
* Analytics Section
* Reports Section
* Dataset Statistics

---

# 🏗️ System Architecture

Locations
↓
Road Dataset
↓
Graph Creation
↓
Adjacency List
↓
BFS / DFS
↓
Dijkstra / A*
↓
Path Reconstruction
↓
Route Optimization
↓
Analytics
↓
Visualization
↓
Final Report

---

# 📂 Folder Structure

```text
Intelligent-Route-Planner-Graph-Algorithms/

├── data/
│   ├── city_roads.csv
│   └── test_roads.csv
│
├── src/
│   ├── graph_builder.py
│   ├── bfs_dfs.py
│   ├── dijkstra.py
│   ├── astar.py
│   ├── route_optimizer.py
│   ├── route_summary.py
│   └── visualizer.py
│
├── outputs/
│
├── images/
│   ├── route-planner-dashboard.png
│   ├── optimal-route-graph.png
│   ├── analytics-dashboard.png
│   ├── generated-report.png
│   └── csv-upload-routing.png
│
├── docs/
│
├── README.md
├── requirements.txt
├── .gitignore
└── main.py
```

---

# 🔧 Installation & Setup

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Project

```bash
uvicorn app:app --reload
```

### Open Browser

```text
http://127.0.0.1:8000
```

---

# ▶️ Project Execution Flow

Load Road Dataset
↓
Create Graph
↓
Generate Adjacency List
↓
Select Source Location
↓
Select Destination Location
↓
Choose Route Mode
↓
Choose Algorithm
↓
Run Dijkstra / A*
↓
Compute Optimal Route
↓
Generate Analytics
↓
Display Visualization
↓
Generate Route Report

---

# 📊 Sample Output

### Input

```text
Source Location:
CBS

Destination Location:
College Road

Route Mode:
Fastest

Algorithm:
Dijkstra
```

### Output

```text
Optimal Route:
CBS → College Road

Distance: 4 km

ETA: 12 min

Cost: ₹10

Nodes Explored: 4

Execution Time: 0.12 ms
```

---

# 📸 Screenshots

## Route Planner Dashboard

```text
images/route-planner-dashboard.png
```

## Optimal Route Graph

```text
images/optimal-route-graph.png
```

## Analytics Dashboard

```text
images/analytics-dashboard.png
```

## Generated Report

```text
images/generated-report.png
```

## CSV Upload Routing

```text
images/csv-upload-routing.png
```

---

# 🎓 Learning Outcomes

Through this project, I learned:

* Graph Representation using Adjacency Lists
* BFS Traversal Technique
* DFS Traversal Technique
* Dijkstra Shortest Path Algorithm
* A* Search Algorithm
* Priority Queue and Min Heap Operations
* Route Optimization Concepts
* Dynamic Dataset Processing
* Graph Visualization Techniques
* Route Analytics Generation
* FastAPI Backend Development
* Dashboard Design Principles
* Software Engineering Best Practices
* GitHub Documentation and Project Presentation

---

# 💼 Skills Demonstrated

* Data Structures & Algorithms
* Graph Theory
* Problem Solving
* Route Optimization
* Python Development
* FastAPI
* Pathfinding Algorithms
* Data Visualization
* Dashboard Development
* Software Design
* GitHub Project Management

---

# 👨‍💻 Author

## Vaidehi Deore

### Intelligent Route Planner Using Graph Algorithms

A DSA-focused route optimization system built using Graph Theory, BFS, DFS, Dijkstra, A* Search, Priority Queues, FastAPI, Dynamic Graph Visualization, and Route Analytics.
