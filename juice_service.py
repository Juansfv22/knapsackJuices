import random
import time
import tracemalloc
from knapsack_engine import solve_knapsack, get_selected_items


def run_experiment(num_orders, capacity, p_min, p_max, v_min, v_max, juice_types_count):
    '''
    Generates random orders and profit margins, then runs the juice production optimization.
    '''

    # Generate random profit margins for each juice type
    juice_profits = {f"Juice_{i}": random.uniform(p_min, p_max) 
                    for i in range(juice_types_count)}
    
    # Generate random orders with volumes and associated juice types
    orders = [(random.randint(v_min, v_max), random.choice(list(juice_profits.keys()))) 
              for _ in range(num_orders)]
    
    # Group orders by juice type
    orders_by_type = {}
    for volume, juice_name in orders:
        orders_by_type.setdefault(juice_name, []).append(volume)
    
    # Run the juice production optimization and return results without internal details
    results = juice_production(capacity, juice_profits, orders_by_type, num_orders)
    keys_to_ignore = ['best_juice', 'selected_volumes']
    return {k: v for k, v in results.items() if k not in keys_to_ignore}


def juice_production(capacity, juice_profits, orders_by_type, num_orders=None):
    '''
    Evaluates each juice type using the knapsack algorithm to find the most profitable production plan.
    '''

    # Initialize variables to track the best result
    max_profit = 0
    best_juice = None
    selected_volumes = []
    
    # Resource tracking
    tracemalloc.start()
    start_time = time.time()
    
    # Evaluate each juice category to find the most profitable one
    for juice_name, volumes in orders_by_type.items():
        profit_margin = juice_profits[juice_name]
        # Prepare items: (weight, value) where value = volume * profit_margin
        items = [(vol, vol * profit_margin) for vol in volumes]
        
        # Solve the knapsack problem for this juice type
        dp_table = solve_knapsack(items, capacity)
        current_profit = dp_table[len(items)][capacity]
        
        if current_profit > max_profit:
            max_profit = current_profit
            best_juice = juice_name
            selected_volumes = get_selected_items(dp_table, items, capacity)
    
    # Final resource usage measurement
    end_time = time.time()
    _, peak_memory = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    
    # Return results in a structured format for visualization
    return {
        'total_profit': max_profit,
        'total_volume': sum(selected_volumes),
        'best_juice': best_juice,
        'selected_volumes': selected_volumes,
        'execution_time': end_time - start_time,
        'memory_kb': peak_memory / 1024
    }
