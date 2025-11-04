import random
import math
import csv

def _geometric_service(p):
    """
    Returns a geometric random variable with mean 1/p.
    k = 1, 2, 3, ...
    """
    if p <= 0 or p > 1:
        raise ValueError("p must be in (0, 1]")
    return math.floor(math.log(1.0 - random.random()) / math.log(1.0 - p)) + 1

def _simulate_geo_geo_1_v2(lambda_rate, mu_service, num_cycles):
    """
    More accurate cycle-by-cycle simulation for Geo/Geo/1.
    """
    queue_wait_times = []  
    service_remaining = 0
    
    total_wait_time_at_service = 0
    total_packets_served = 0
    total_busy_cycles = 0
    total_residual_time = 0

    for cycle in range(num_cycles):
        # updating queue wait times 
        for i in range(len(queue_wait_times)):
            queue_wait_times[i] += 1
            
        # departure handling
        if service_remaining > 0:
            service_remaining -= 1
            if service_remaining == 0:
                total_packets_served += 1
        
        # arrival handling
        if random.random() < lambda_rate:
            queue_wait_times.append(0) 
            
        # service start handling
        if service_remaining == 0 and len(queue_wait_times) > 0:
            wait_time = queue_wait_times.pop(0)
            total_wait_time_at_service += wait_time
            service_remaining = _geometric_service(mu_service)

        if service_remaining > 0:
            total_busy_cycles += 1
        total_residual_time += service_remaining

    avg_wait = total_wait_time_at_service / total_packets_served if total_packets_served > 0 else 0
    avg_occ = total_busy_cycles / num_cycles
    avg_res = total_residual_time / num_cycles
    
    return avg_wait, avg_occ, avg_res

def _save_problem_1_csv(lambdas, ana_waits, sim_waits, ana_occs, sim_occs, ana_ress, sim_ress):
    with open('problem1_wait.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['lambda', 'analytical_wait', 'simulation_wait'])
        for i in range(len(lambdas)):
            writer.writerow([lambdas[i], ana_waits[i], sim_waits[i]])
            
    with open('problem1_occ.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['lambda', 'analytical_occ', 'simulation_occ'])
        for i in range(len(lambdas)):
            writer.writerow([lambdas[i], ana_occs[i], sim_occs[i]])
            
    with open('problem1_res.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['lambda', 'analytical_res', 'simulation_res'])
        for i in range(len(lambdas)):
            writer.writerow([lambdas[i], ana_ress[i], sim_ress[i]])

def run_problem_1():
    print("--- Problem 1: Geo/Geo/1 Queue ---")
    print("Avg Service Time = 4 cycles (mu = 0.25)")
    print("-" * 70)
    print(f"{'Lambda':<8} | {'Analytics':<25} | {'Simulation':<25}")
    print(f"{'':<8} | {'Wait':<8} {'Occ':<8} {'Res':<8} | {'Wait':<8} {'Occ':<8} {'Res':<8}")
    print("-" * 70)

    MU = 0.25
    E_S = 1.0 / MU
    NUM_CYCLES = 2_000_000

    lambdas, ana_waits, sim_waits, ana_occs, sim_occs, ana_ress, sim_ress = [], [], [], [], [], [], []

    lambda_val = 0.02
    while lambda_val <= 0.241:
        
        # Analytical 
        rho = lambda_val * E_S
        ana_wait = (lambda_val * (1 - MU)) / (MU * (MU - lambda_val))
        ana_occ = rho
        ana_res = (lambda_val * (1 - MU)) / (MU**2)

        # Simulation 
        sim_wait, sim_occ, sim_res = _simulate_geo_geo_1_v2(lambda_val, MU, NUM_CYCLES)

        print(f"{lambda_val:<8.2f} | {ana_wait:<8.3f} {ana_occ:<8.3f} {ana_res:<8.3f} | {sim_wait:<8.3f} {sim_occ:<8.3f} {sim_res:<8.3f}")
        
        lambdas.append(lambda_val)
        ana_waits.append(ana_wait)
        sim_waits.append(sim_wait)
        ana_occs.append(ana_occ)
        sim_occs.append(sim_occ)
        ana_ress.append(ana_res)
        sim_ress.append(sim_res)
        
        lambda_val += 0.02
        
    _save_problem_1_csv(lambdas, ana_waits, sim_waits, ana_occs, sim_occs, ana_ress, sim_ress)
    print("\nProblem 1 data saved to problem1_wait.csv, problem1_occ.csv, and problem1_res.csv\n")


