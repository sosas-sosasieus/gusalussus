"""
Main CLI interface for the nuclear simulation program.
"""

import os
import sys
from typing import Tuple, Optional
from grid_world import GridWorld
from nuke_types import get_nuke, list_nukes, get_nuke_display_info, NUKE_DATABASE
from simulation import Simulation
from visualization import SimulationVisualizer


class NukeSimulator:
    """Interactive CLI interface for the nuclear simulation."""

    def __init__(self):
        self.grid: Optional[GridWorld] = None
        self.simulation: Optional[Simulation] = None
        self.visualizer: Optional[SimulationVisualizer] = None

    def clear_screen(self):
        """Clear the terminal screen."""
        os.system('clear' if os.name == 'posix' else 'cls')

    def print_header(self):
        """Print application header."""
        print("\n" + "="*70)
        print(" "*15 + "NUCLEAR DETONATION SIMULATOR")
        print(" "*18 + "Educational/Game Demonstration")
        print("="*70 + "\n")

    def print_menu(self):
        """Print main menu."""
        print("\n--- MAIN MENU ---")
        print("1. Initialize new world")
        print("2. View world map")
        print("3. Detonate a nuke")
        print("4. View nuke database")
        print("5. Multiple detonations")
        print("6. Export results")
        print("7. View summary report")
        print("8. Exit")
        print()

    def initialize_world(self):
        """Initialize a new grid world."""
        print("\n--- WORLD INITIALIZATION ---")
        try:
            width = self.get_int_input("Enter world width (default 500): ", 500, 100, 1000)
            height = self.get_int_input("Enter world height (default 500): ", 500, 100, 1000)
            use_seed = self.get_yes_no_input("Use random seed for reproducibility? (y/n): ")

            seed = None
            if use_seed:
                seed = self.get_int_input("Enter seed value (any integer): ", 42, 0, 999999)

            print(f"\nGenerating {width}x{height} world...")
            self.grid = GridWorld(width=width, height=height, seed=seed)
            self.simulation = Simulation(self.grid)
            self.visualizer = SimulationVisualizer(self.grid)
            print(f"✓ World initialized successfully!")

        except ValueError as e:
            print(f"✗ Invalid input: {e}")

    def view_world_map(self):
        """Display the world map."""
        if not self.grid:
            print("✗ No world initialized. Use option 1 first.")
            return

        print("\nGenerating world map visualization...")
        fig = self.visualizer.plot_world_state()

        save = self.get_yes_no_input("Save map to file? (y/n): ")
        if save:
            filename = input("Enter filename (without extension): ").strip()
            self.visualizer.save(f"{filename}_world_map.png")
        else:
            self.visualizer.show()

    def view_nuke_database(self):
        """Display all available nukes."""
        print("\n--- NUCLEAR WEAPONS DATABASE ---\n")
        for nuke_id in list_nukes():
            print(get_nuke_display_info(nuke_id))
            print()

    def detonate_single_nuke(self):
        """Execute a single nuclear detonation."""
        if not self.simulation or not self.grid:
            print("✗ No world initialized. Use option 1 first.")
            return

        print("\n--- SINGLE DETONATION ---")

        # Select nuke
        nukes = list_nukes()
        print("\nAvailable nukes:")
        for i, nuke_id in enumerate(nukes, 1):
            nuke = get_nuke(nuke_id)
            print(f"  {i}. {nuke.name} ({nuke.yield_kilotons} KT)")

        choice = self.get_int_input("Select nuke (number): ", 1, 1, len(nukes))
        nuke_id = nukes[choice - 1]
        nuke = get_nuke(nuke_id)

        # Get location
        print(f"\nEnter detonation coordinates (0-{self.grid.width-1}, 0-{self.grid.height-1}):")
        x = self.get_int_input("  X coordinate: ", 250, 0, self.grid.width - 1)
        y = self.get_int_input("  Y coordinate: ", 250, 0, self.grid.height - 1)

        # Optional wind
        wind_dir = None
        use_wind = self.get_yes_no_input("Apply wind direction for fallout? (y/n): ")
        if use_wind:
            wind_x = self.get_float_input("Wind direction X (-1 to 1): ", 0.0)
            wind_y = self.get_float_input("Wind direction Y (-1 to 1): ", 0.0)
            magnitude = (wind_x ** 2 + wind_y ** 2) ** 0.5
            if magnitude > 0:
                wind_dir = (wind_x / magnitude, wind_y / magnitude)

        # Execute
        print(f"\nDetonating {nuke.name} at ({x}, {y})...")
        result = self.simulation.detonate(nuke, (x, y), wind_dir)

        # Display report
        print(result.generate_report())

        # Visualize
        visualize = self.get_yes_no_input("Display visualization? (y/n): ")
        if visualize:
            print("Generating visualization...")
            fig = self.visualizer.plot_detonation(result)

            save = self.get_yes_no_input("Save visualization to file? (y/n): ")
            if save:
                filename = input("Enter filename (without extension): ").strip()
                self.visualizer.save(f"{filename}_detonation.png")
            else:
                self.visualizer.show()

    def multiple_detonations(self):
        """Execute multiple detonations."""
        if not self.simulation or not self.grid:
            print("✗ No world initialized. Use option 1 first.")
            return

        print("\n--- MULTIPLE DETONATIONS ---")
        num_detonations = self.get_int_input("Number of detonations: ", 2, 1, 10)

        for i in range(num_detonations):
            print(f"\n--- Detonation {i+1}/{num_detonations} ---")

            # Select nuke
            nukes = list_nukes()
            print("Available nukes:", ", ".join([get_nuke(nid).name for nid in nukes]))
            choice = self.get_int_input("Select nuke (number): ", 1, 1, len(nukes))
            nuke_id = nukes[choice - 1]
            nuke = get_nuke(nuke_id)

            # Get location
            x = self.get_int_input(f"  X coordinate (0-{self.grid.width-1}): ", 250, 0, self.grid.width - 1)
            y = self.get_int_input(f"  Y coordinate (0-{self.grid.height-1}): ", 250, 0, self.grid.height - 1)

            print(f"Detonating {nuke.name} at ({x}, {y})...")
            result = self.simulation.detonate(nuke, (x, y))
            print(f"✓ Detonation {i+1} complete. Casualties: {result.get_total_casualties():,}")

        # Display combined results
        print(self.simulation.generate_summary_report())

        # Visualize
        visualize = self.get_yes_no_input("Display combined visualization? (y/n): ")
        if visualize:
            print("Generating visualization...")
            fig = self.visualizer.plot_multiple_detonations(self.simulation)

            save = self.get_yes_no_input("Save visualization to file? (y/n): ")
            if save:
                filename = input("Enter filename (without extension): ").strip()
                self.visualizer.save(f"{filename}_multiple.png")
            else:
                self.visualizer.show()

    def export_results(self):
        """Export simulation results to JSON."""
        if not self.simulation or len(self.simulation.detonations) == 0:
            print("✗ No detonations to export. Run a detonation first.")
            return

        filename = input("Enter output filename (without extension): ").strip()
        if not filename:
            filename = "simulation_results"

        output_file = f"{filename}.json"
        self.simulation.export_to_json(output_file)
        print(f"✓ Results exported to {output_file}")

    def view_summary_report(self):
        """Display summary report of all simulations."""
        if not self.simulation or len(self.simulation.detonations) == 0:
            print("✗ No detonations to summarize. Run a detonation first.")
            return

        print(self.simulation.generate_summary_report())

    @staticmethod
    def get_int_input(prompt: str, default: int = None, min_val: int = None, max_val: int = None) -> int:
        """Get integer input from user with validation."""
        while True:
            try:
                value = input(prompt).strip()
                if not value and default is not None:
                    return default
                value = int(value)
                if min_val is not None and value < min_val:
                    print(f"  Value must be >= {min_val}")
                    continue
                if max_val is not None and value > max_val:
                    print(f"  Value must be <= {max_val}")
                    continue
                return value
            except ValueError:
                print("  Invalid input. Please enter an integer.")

    @staticmethod
    def get_float_input(prompt: str, default: float = 0.0) -> float:
        """Get float input from user."""
        while True:
            try:
                value = input(prompt).strip()
                if not value:
                    return default
                return float(value)
            except ValueError:
                print("  Invalid input. Please enter a decimal number.")

    @staticmethod
    def get_yes_no_input(prompt: str) -> bool:
        """Get yes/no input from user."""
        while True:
            response = input(prompt).strip().lower()
            if response in ('y', 'yes'):
                return True
            elif response in ('n', 'no'):
                return False
            else:
                print("  Please enter 'y' or 'n'.")

    def run(self):
        """Main application loop."""
        self.clear_screen()
        self.print_header()

        while True:
            self.print_menu()
            choice = input("Enter your choice (1-8): ").strip()

            if choice == '1':
                self.initialize_world()
            elif choice == '2':
                self.view_world_map()
            elif choice == '3':
                self.detonate_single_nuke()
            elif choice == '4':
                self.view_nuke_database()
            elif choice == '5':
                self.multiple_detonations()
            elif choice == '6':
                self.export_results()
            elif choice == '7':
                self.view_summary_report()
            elif choice == '8':
                print("\n✓ Thank you for using Nuclear Simulator. Goodbye!")
                sys.exit(0)
            else:
                print("✗ Invalid choice. Please try again.")

            input("\nPress Enter to continue...")


def main():
    """Application entry point."""
    try:
        simulator = NukeSimulator()
        simulator.run()
    except KeyboardInterrupt:
        print("\n\n✓ Simulation interrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n✗ An unexpected error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
