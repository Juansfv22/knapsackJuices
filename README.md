# Juice Production Optimizer 🧃

A Python-based optimization tool designed to maximize profit in a juice factory. By leveraging the **0-1 Knapsack Algorithm**, this project determines the ideal selection of production orders based on factory capacity, juice volume, and associated profit margins.

The project functions both as a **benchmark tool** for algorithmic analysis (time/memory) and as a **production-ready solver** for real-world scenarios.

## 🚀 Key Features
- **Knapsack 0-1 Engine:** Custom implementation including the DP matrix and backtracking to identify selected items.
- **Dual Mode Execution:** 
    - **Benchmark Mode:** Generates random test cases to analyze performance scaling.
    - **Single Run Mode:** Processes specific, user-defined production data.
- **Data Visualization:** Automatically generates plots for Resource vs. Orders and Profit vs. Volume.
- **Detailed Analytics:** Export results to CSV and a comprehensive PDF analysis report included.

## 🛠 Project Structure
- `main.py`: The entry point. Coordinates configuration loading and execution.
- `knapsack_engine.py`: Core logic for the Knapsack matrix and path recovery.
- `juice_service.py`: Business logic layer managing juice types and order processing.
- `data_visualizer.py`: Handles the generation of Matplotlib charts and CSV exports.
- `/results`: Stores generated graphs and data logs.

## ⚙️ Configuration (`config.json`)
The project behavior is entirely controlled via the `config.json` file. 

### 1. Benchmark Settings (`simulation`)
Used when analyzing algorithm performance:
- `"test_cases"`: List of integers representing the number of orders to test.
- `"max_capacity_range"`: `[min, max]` limits for random factory capacity.
- `"juice_types_count"`: Number of different juice varieties.

### 2. Order Parameters (`orders`)
- `"volume_range"`: `[min, max]` liters per order.
- `"profit_range"`: `[min, max]` profit value per liter.

### 3. Output Configuration (`output`)
Settings to manage where and how the execution results are stored:
- `"results_dir"`: The name of the directory where graphs and CSV files will be saved (default: `"results"`).
- `"save_results"`: A boolean flag (**`true`**/**`false`**) to determine whether to export the output files after execution.

### 4. Real Case Execution (`single_run`)
To run a specific scenario instead of a benchmark, configure this section:
- **`"enabled"`**: Set to **`true`** to run your custom data; **`false`** to run the benchmark.
- `"capacity"`: The maximum capacity of the factory for this run.
- `"profits"`: Key-value pairs defining the profit per liter for each juice type.
- `"orders"`: Lists of specific volumes requested for each juice type.

## 📥 Installation & Usage
1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <project-name>
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the project
   ```bash
   python main.py
   ```

## 📊 Results & Analysis
All generated outputs are stored in the `/results` directory:

### Graphs (Visual Analysis)
- **Space and Memory vs. Number of Orders:** Shows the computational cost and memory footprint scaling.
- **Profit and Volume Produced vs. Number of Orders:** Visualizes the production efficiency and financial yield.

### CSV Data Logs
- **Benchmark Registry:** A detailed log of each random test case, including its variables and performance results.
- **Real-World Results:** A specific file containing the inputs and the optimal solution for cases where `single_run` was enabled.

### Documentation
- **Project Report (PDF):** A deep-dive analysis covering the project's foundation, the justification for using the Knapsack algorithm, efficiency analysis (Big O), and final conclusions.

## Collaborations
Contributions are welcome through issues or pull requests. Feel free to use this code as a reference or starting point for your own projects.