import json
import random
from juice_service import run_experiment, juice_production
from data_visualizer import export_and_plot, save_real_results


def load_config(file_path='config.json'):
   '''
   load configuration from JSON file
   '''

   with open(file_path, 'r') as f:
      return json.load(f)


def main():
   '''
   Main function to run juice production simulations based on configuration parameters.
   '''

   # Load JSON configuration
   config = load_config()
   
   # Extract parameters from config
   test_cases = config['simulation']['test_cases']
   cap_min, cap_max = config['simulation']['max_capacity_range']
   juice_types_count = config['simulation']['juice_types_count']
   v_min, v_max = config['orders']['volume_range']
   p_min, p_max = config['orders']['profit_range']
   output_dir = config['output']['results_dir']
   should_save_results = config['output']['save_results']
   capacity = random.randint(cap_min, cap_max)
   
   print(f"--- Starting Production Simulation (Capacity: {capacity}) ---")
   
   # Run experiment for each test case and collect results
   results = []
   for num_orders in test_cases:
      results.append(run_experiment(num_orders, capacity, p_min, p_max, v_min, v_max, juice_types_count))
   
   # Save results and generate plots if configured to do so
   if should_save_results:
      export_and_plot(test_cases, results, capacity, output_dir)

   # Optionally run a single experiment with specific parameters from config
   if config['single_run']['enabled']:
      print("\n--- Running Single Experiment with Specific Parameters ---")
      single_capacity = config['single_run']['capacity']
      single_profits = config['single_run']['profits']
      single_orders = config['single_run']['orders']
      
      # It's not necessary to run the full experiment function here since we have specific parameters, we can directly call juice_production
      # However, config must provide profits and orders in the correct format for juice_production
      single_result = juice_production(single_capacity, single_profits, single_orders)
      save_real_results(single_profits, single_orders, single_result, output_dir)


if __name__ == "__main__":
   main()
