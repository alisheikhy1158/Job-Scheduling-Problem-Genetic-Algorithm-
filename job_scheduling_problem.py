import random
import math

# --------------------------
#  Fitness and makespan
# --------------------------
def makespan(chromosome, jobs, m):
    """Calculate makespan (max machine load)."""
    loads = [0] * m
    for job_idx, machine in enumerate(chromosome):
        loads[machine] += jobs[job_idx]
    return max(loads), loads

# --------------------------
#  Genetic Algorithm Class
# --------------------------
class GeneticScheduler:
    def __init__(self, jobs, m, pop_size=100, generations=200, 
                 crossover_rate=0.9, mutation_rate=0.1, 
                 tournament_k=3, elite_size=2):
        self.jobs = jobs
        self.m = m
        self.n = len(jobs)
        self.pop_size = pop_size
        self.generations = generations
        self.crossover_rate = crossover_rate
        self.mutation_rate = mutation_rate
        self.tournament_k = tournament_k
        self.elite_size = elite_size

    def initial_population(self):
        return [[random.randrange(self.m) for _ in range(self.n)] for _ in range(self.pop_size)]

    def fitness(self, chrom):
        ms, _ = makespan(chrom, self.jobs, self.m)
        return 1 / (1 + ms)  # smaller makespan → higher fitness

    def tournament_selection(self, population, fitnesses):
        best = None
        best_fit = -1
        for _ in range(self.tournament_k):
            i = random.randrange(len(population))
            if fitnesses[i] > best_fit:
                best = population[i]
                best_fit = fitnesses[i]
        return best.copy()

    def crossover(self, p1, p2):
        if random.random() > self.crossover_rate:
            return p1.copy(), p2.copy()
        point = random.randint(1, self.n - 1)
        c1 = p1[:point] + p2[point:]
        c2 = p2[:point] + p1[point:]
        return c1, c2

    def mutate(self, chrom):
        for i in range(self.n):
            if random.random() < self.mutation_rate:
                chrom[i] = random.randrange(self.m)

    def evolve(self):
        population = self.initial_population()
        best_chrom = None
        best_fit = -1

        for gen in range(self.generations):
            fitnesses = [self.fitness(ch) for ch in population]

            # track best
            for ch, f in zip(population, fitnesses):
                if f > best_fit:
                    best_fit = f
                    best_chrom = ch.copy()

            # elitism
            ranked = sorted(zip(population, fitnesses), key=lambda x: x[1], reverse=True)
            new_pop = [x[0].copy() for x in ranked[:self.elite_size]]

            # create new population
            while len(new_pop) < self.pop_size:
                p1 = self.tournament_selection(population, fitnesses)
                p2 = self.tournament_selection(population, fitnesses)
                c1, c2 = self.crossover(p1, p2)
                self.mutate(c1)
                self.mutate(c2)
                new_pop.append(c1)
                if len(new_pop) < self.pop_size:
                    new_pop.append(c2)

            population = new_pop

            # print progress occasionally
            if (gen + 1) % (self.generations // 10 or 1) == 0:
                ms = makespan(best_chrom, self.jobs, self.m)[0]
                print(f"Generation {gen+1}/{self.generations} - Best makespan: {ms}")

        final_ms, final_loads = makespan(best_chrom, self.jobs, self.m)
        return best_chrom, final_ms, final_loads

# --------------------------
#  Example Run
# --------------------------
if __name__ == "__main__":
    random.seed(67)

    jobs = [82, 15, 4, 95, 36, 32, 29, 18, 95, 14]
    machines = random.randint(2, 5)

    print("Jobs:", jobs)
    total_time = sum(jobs)
    print("Total processing time:", total_time)
    print("Ideal balanced (lower bound):", math.ceil(total_time / machines))

    ga = GeneticScheduler(
        jobs, machines,
        pop_size=100,
        generations=200,
        crossover_rate=0.9,
        mutation_rate=0.1,
        tournament_k=3,
        elite_size=2
    )

    best_chrom, best_ms, best_loads = ga.evolve()

    print("\nBest schedule found:")
    print("Assignment (job → machine):", best_chrom)
    print("Machine loads:", best_loads)
    print("Final makespan:", best_ms)
