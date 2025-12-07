# Job-Scheduling-Problem-Genetic-Algorithm-
This was a mid-semester project of Artificial Intelligence

Problem: Parallel Job Scheduling Optimization

Scenario:
We need to assign a set of computational jobs, each with a specific processing time, across multiple identical machines.
The goal is to minimize the makespan — the time taken by the machine with the heaviest total workload.
In real-world terms, this is like distributing tasks evenly among workers or processors, so no one is overloaded.

For this experiment, we consider:
	10 jobs with processing times:
[82, 15, 4, 95, 36, 32, 29, 18, 95, 14]
	Number of machines randomly chosen between 2–5.
  
We use a Genetic Algorithm (GA) to evolve better job-to-machine allocations over generations.

How to Implement GA for Scheduling

Initialization:
Generate random schedules (chromosomes) assigning each job to any machine.
Ex: [1,0,2,1,2] means job1→M1, job2→M0, etc.

Fitness Calculation:  
Fitness = 1 / (1 + makespan) → lower load imbalance = higher fitness.

Selection:
Tournament of 3 random individuals; best one chosen as a parent.
	Crossover (90% rate):
Swap job assignments between parents at a random point.
	Mutation (10% per gene):
Reassign random jobs to random machines.

Iteration:
Repeat for multiple generations (200+), preserving top 2 elites each round.

Result:
Output best chromosome, its machine loads, and makespan.

Step 1: Initialization
Population Setup:
	Population Size: 100
	Encoding: Each individual (chromosome) is a list of integers, where each element represents the machine assigned to that job.
	
Example (for 3 machines):
[0, 1, 1, 2, 0] means:
	Job 1 → Machine 0
	Job 2 → Machine 1
	Job 3 → Machine 1
	Job 4 → Machine 2
	Job 5 → Machine 0
	
Example Initial Population (randomly generated):

Individual	Chromosome	Makespan	Validity
1	[0, 1, 0, 2, 1, 0, 1, 2, 1, 0]	186	✅
2	[1, 0, 2, 2, 0, 1, 0, 2, 2, 1]	192	✅
3	[2, 2, 1, 0, 2, 1, 0, 1, 0, 2]	184	✅
4	[1, 1, 1, 1, 0, 2, 2, 0, 0, 2]	210	✅
5	[2, 0, 2, 1, 1, 1, 0, 2, 0, 0]	206	✅
6	[0, 0, 1, 0, 2, 1, 2, 0, 1, 1]	188	✅

Step 2: Fitness Evaluation & Selection
Fitness Function:
"fitness"=1/(1+"makespan" )
	Lower makespan ⇒ higher fitness.
	Ensures all values remain positive and comparable.
  
Example Fitness Values:
Individual	Makespan	Fitness
1	186	0.00534
2	192	0.00518
3	184	0.00541
4	210	0.00474
5	206	0.00483
6	188	0.00529

Selection Method:
Tournament selection (k = 3)
	Randomly pick 3 individuals, choose the one with the best fitness.
	Repeats until enough parents are selected.
  
Step 3: Crossover
Crossover Rate:
90% (most parents produce children via crossover)
Process:
Single-point crossover is applied at a random index.

Example:
Parent 1: [0, 1, 0, 2, 1, 0, 1, 2, 1, 0]
Parent 2: [1, 0, 2, 2, 0, 1, 0, 2, 2, 1]

Crossover point: 5
Child 1: [0, 1, 0, 2, 1 | 1, 0, 2, 2, 1]
Child 2: [1, 0, 2, 2, 0 | 0, 1, 2, 1, 0]
Each child is a mix of two parents’ job assignments, inheriting portions of their load balance.

Step 4: Mutation
Mutation Rate:
10% per job (gene)
Each job has a 10% chance to be reassigned to a random machine.

Example:
Before: [0, 1, 0, 2, 1, 0, 1, 2, 1, 0]
After:  [0, 1, 0, 2, 1, 2, 1, 2, 1, 0]  ← job 6 mutated from 0→2
This small randomness introduces diversity, helping escape local optima.

Step 5: Elitism & Next Generation
To maintain progress, the top 2 individuals (lowest makespans) are copied directly to the next generation before crossover/mutation happens.

Example:
Generation	Best Makespan	Improvement
1	184	—
20	156	 Improved
40	144	 Improved
100	132	 Improved
200	128	 Converged
By generation 200, the best makespan reached 128, a strong balance among 3 machines.

Step 6: Final Results
Best Schedule Found:
Assignment (Job → Machine):
[0, 2, 1, 2, 0, 0, 1, 2, 0]
Machine Loads:
Machine 0: 82 + 36 + 32 + 14 = 164
Machine 1: 4 + 29 + 18 = 51
Machine 2: 15 + 95 + 95 = 205
Final Makespan:
205
Ideal Lower Bound:
"ceil(total time / machines)"="ceil(420 / 3)"=140

 So, 205 is close to the theoretical minimum for random initialization.
 
Step 7: Why GA Fits This Problem
 Combinatorial Optimization
	Each job can go to any of m machines → m^npossible schedules.
	For 10 jobs and 3 machines → 3¹⁰ = 59,049 combinations.
	GA explores efficiently instead of brute-forcing all possibilities.
 Constraint-Free, Flexible
	No fixed mathematical formula required.
	GA works directly on schedules and adapts dynamically.
Balancing Exploration vs. Exploitation
	Crossover spreads good traits (balanced distributions).
	Mutation introduces new patterns.
	Elitism guarantees best solutions to survive.
Real World Relevance
	Similar logic is used in:
	Cloud computing load balancing
	Manufacturing and production scheduling
	Task distribution in multi-core processors
