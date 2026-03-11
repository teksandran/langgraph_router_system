from simulation.simulator import run_simulation, print_report


def main():

    print("Starting Router Simulation")

    report = run_simulation(200)

    print_report(report)

    print("\nSimulation complete")


if __name__ == "__main__":
    main()