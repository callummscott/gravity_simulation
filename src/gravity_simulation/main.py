""" Module for executing n-body gravity simulation and plotting its results in 3D. """


from gravity_simulation.classes.config import Config
from gravity_simulation.energy import print_gravitational_boundedness
from gravity_simulation.plotter import log_positions, plot_logs
from gravity_simulation.motion_calcs import initialise_particles, simulate_timestep
from gravity_simulation.particle_setup import get_configured_particles


def main() -> None:
    CFG = Config()
    particles = get_configured_particles(CFG)

    print_gravitational_boundedness(particles, CFG)
    
    CFG.logger.info("'Running main.'")
    position_logs = { ptcl.id: list() for ptcl in particles }
    position_logs = log_positions(particles, position_logs)
    
    initialise_particles(particles, CFG)
    for i in range(CFG.timesteps + 1):
        CFG.logger.info(f"'Running timestep' #{i}.")
        simulate_timestep(particles, CFG)
        if i % CFG.simple_log_rate == 0:
            CFG.logger.info(f"Logging updated positions: {[ptcl.position for ptcl in particles]}")
            position_logs = log_positions(particles, position_logs)
    
    plot_logs(position_logs, CFG)
