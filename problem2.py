import random
import math
import csv

def _simulate_priority_geo_d_1(lambda_1, lambda_2, service_time_d, num_cycles):
    """
    Simulates two Geo/D/1 queues with non-preemptive priority.
    Queue 1 is HIGH priority, Queue 2 is LOW priority.
    """
    
    queue_1_waits = []  # high priority
    queue_2_waits = []  # low priority
    service_remaining = 0
    serving_q1 = False
    
    total_wait_q1, total_served_q1, total_occ_q1 = 0, 0, 0
    total_wait_q2, total_served_q2, total_occ_q2 = 0, 0, 0
    total_residual_time = 0

    for cycle in range(num_cycles):
        
        for i in range(len(queue_1_waits)): queue_1_waits[i] += 1
        for i in range(len(queue_2_waits)): queue_2_waits[i] += 1
            
        # departure handling
        if service_remaining > 0:
            service_remaining -= 1
            if service_remaining == 0:
                if serving_q1: total_served_q1 += 1
                else: total_served_q2 += 1
        
        # arrival handling
        if random.random() < lambda_1: queue_1_waits.append(0)
        if random.random() < lambda_2: queue_2_waits.append(0)
            
        # service start handling, priority arbitration
        if service_remaining == 0:
            if len(queue_1_waits) > 0:  # high-priority Q1
                total_wait_q1 += queue_1_waits.pop(0)
                service_remaining = service_time_d
                serving_q1 = True
            elif len(queue_2_waits) > 0:  # low-priority Q2
                total_wait_q2 += queue_2_waits.pop(0)
                service_remaining = service_time_d
                serving_q1 = False

        if service_remaining > 0:
            if serving_q1: total_occ_q1 += 1
            else: total_occ_q2 += 1
        total_residual_time += service_remaining

    avg_wait_1 = total_wait_q1 / total_served_q1 if total_served_q1 > 0 else 0
    avg_occ_1 = total_occ_q1 / num_cycles
    avg_wait_2 = total_wait_q2 / total_served_q2 if total_served_q2 > 0 else 0
    avg_occ_2 = total_occ_q2 / num_cycles
    avg_residual = total_residual_time / num_cycles
    
    return avg_wait_1, avg_occ_1, avg_wait_2, avg_occ_2, avg_residual

def _save_problem_2_csv(lambdas, ana_w1, sim_w1, ana_o1, sim_o1, ana_w2, sim_w2, ana_o2, sim_o2, ana_res, sim_res):
    with open('problem2_wait.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['lambda', 'analytical_wait_q1', 'simulation_wait_q1', 'analytical_wait_q2', 'simulation_wait_q2'])
        for i in range(len(lambdas)):
            writer.writerow([lambdas[i], ana_w1[i], sim_w1[i], ana_w2[i], sim_w2[i]])
            
    with open('problem2_occ.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['lambda', 'analytical_occ_q1', 'simulation_occ_q1', 'analytical_occ_q2', 'simulation_occ_q2'])
        for i in range(len(lambdas)):
            writer.writerow([lambdas[i], ana_o1[i], sim_o1[i], ana_o2[i], sim_o2[i]])
            
    with open('problem2_res.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['lambda', 'analytical_res', 'simulation_res'])
        for i in range(len(lambdas)):
            writer.writerow([lambdas[i], ana_res[i], sim_res[i]])

def run_problem_2():
    print("\n--- Problem 2: Two Geo/D/1 Queues with Priority ---")
    print("Service Time D = 4 cycles")
    print("Queue 1 (High Priority), Queue 2 (Low Priority)")
    print("-" * 78)
    print(f"{'Lambda':<7} | {'Analytics Q1':<14} | {'Sim Q1':<14} | {'Analytics Q2':<20} | {'Sim Q2':<20}")
    print(f"{'(L1=L2)':<7} | {'Wait':<7} {'Occ':<7} | {'Wait':<7} {'Occ':<7} | {'Wait':<10} {'Occ':<10} | {'Wait':<10} {'Occ':<10}")
    print("-" * 78)

    D = 4
    E_S = D
    E_S_S_minus_1 = D * (D - 1)
    NUM_CYCLES = 2_000_000

    lambdas, ana_w1, sim_w1, ana_o1, sim_o1 = [], [], [], [], []
    ana_w2, sim_w2, ana_o2, sim_o2 = [], [], [], []
    ana_res, sim_res = [], []

    lambda_val = 0.01
    while lambda_val <= 0.121:
        lambda_1 = lambda_val
        lambda_2 = lambda_val
        
        # Analytical 
        rho_1 = lambda_1 * E_S
        rho_2 = lambda_2 * E_S
        rho_total = rho_1 + rho_2
        W_0 = (lambda_1 + lambda_2) * E_S_S_minus_1 / 2.0
        
        ana_wait_1 = W_0 / (1 - rho_1)
        ana_occ_1 = rho_1
        ana_wait_2 = W_0 / ((1 - rho_1) * (1 - rho_total))
        ana_occ_2 = rho_2
        ana_res_val = W_0
        
        # Simulation 
        sim_w1_val, sim_o1_val, sim_w2_val, sim_o2_val, sim_res_val = \
            _simulate_priority_geo_d_1(lambda_1, lambda_2, D, NUM_CYCLES)
            
        print(f"{lambda_val:<7.2f} | {ana_wait_1:<7.3f} {ana_occ_1:<7.3f} | {sim_w1_val:<7.3f} {sim_o1_val:<7.3f} | {ana_wait_2:<10.3f} {ana_occ_2:<10.3f} | {sim_w2_val:<10.3f} {sim_o2_val:<10.3f}")

        lambdas.append(lambda_val)
        ana_w1.append(ana_wait_1); sim_w1.append(sim_w1_val)
        ana_o1.append(ana_occ_1); sim_o1.append(sim_o1_val)
        ana_w2.append(ana_wait_2); sim_w2.append(sim_w2_val)
        ana_o2.append(ana_occ_2); sim_o2.append(sim_o2_val)
        ana_res.append(ana_res_val); sim_res.append(sim_res_val)

        lambda_val += 0.01

    _save_problem_2_csv(lambdas, ana_w1, sim_w1, ana_o1, sim_o1, ana_w2, sim_w2, ana_o2, sim_o2, ana_res, sim_res)
    print("\nProblem 2 data saved to problem2_wait.csv, problem2_occ.csv, and problem2_res.csv\n")



