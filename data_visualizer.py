import pandas as pd
import matplotlib.pyplot as plt
import os
import csv


def export_and_plot(test_cases,results, capacity, output_dir):
    '''
    Exports results to CSV and generates plots for profit vs volume and performance metrics according to the number of orders.
    '''

    # Ensure output directory exists
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    # Export results to CSV
    df = pd.DataFrame(results)
    df.insert(0, 'num_orders', test_cases) # Add the number of orders as the first column
    with open(f'{output_dir}/experiments.csv', 'w', newline='', encoding='utf-8') as f:
        # Clarify the capacity used for those results in the header
        f.write(f'# Experiment results for capacity: {capacity}\n')
        df.to_csv(f, index=False)
    print(f"Results saved to: {os.path.abspath(f'{output_dir}/experiments.csv')}")

    # Plot 1: Profit vs Volume
    plt.figure(figsize=(10, 5))
    plt.plot(df['num_orders'], df['total_profit'], marker='o', label='Total Profit')
    plt.plot(df['num_orders'], df['total_volume'], marker='s', label='Total Volume')
    plt.xlabel('Number of Orders')
    plt.ylabel('Value')
    plt.title('Profit and Volume vs Number of Orders')
    plt.legend()
    plt.grid(True)
    plt.savefig('results/profit_volume.png')
    plt.close()
    print(f"Profit vs Volume plot saved to: {os.path.abspath('results/profit_volume.png')}")

    # Plot 2: Performance (Time & Memory)
    _, ax1 = plt.subplots(figsize=(10, 5))
    ax1.set_xlabel('Number of Orders')
    ax1.set_ylabel('Time (s)', color='tab:blue')
    ax1.plot(df['num_orders'], df['execution_time'], color='tab:blue', marker='d', label='Time')
    ax2 = ax1.twinx()
    ax2.set_ylabel('Memory (KB)', color='tab:red')
    ax2.plot(df['num_orders'], df['memory_kb'], color='tab:red', marker='x', label='Memory')
    plt.title('Execution Time and Memory Usage')
    plt.grid(True)
    plt.savefig('results/performance.png')
    plt.close()
    print(f"Performance plot saved to: {os.path.abspath('results/performance.png')}")


def save_real_results(profits, orders, results, output_dir):
    '''
    Saves the real experiment results to a CSV file, appending if the file already exists.
    '''

    # Ensure output directory exists
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    row = {
        'profits': profits,
        'orders': orders,
        **results
    }     # Combine the dictionaries into a single row for CSV output
    cols = row.keys()   # Get the column names from the combined dictionary

    # Append the results to the CSV file for a new single case, or create it if it doesn't exist
    with open(f'{output_dir}/real_results.csv', 'a', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=cols)
        if f.tell() == 0:  # Write header only if file is new
            writer.writeheader()
        writer.writerow(row)
    print(f"Real experiment results saved to: {os.path.abspath(f'{output_dir}/real_results.csv')}")