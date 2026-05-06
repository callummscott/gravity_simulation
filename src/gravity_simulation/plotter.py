""" Module for logging and plotting `Particles`. """

import matplotlib.pyplot as plt

from gravity_simulation.data_types import PositionLog, Particles
from gravity_simulation.classes.config import Config


def log_positions(particles: Particles, position_log: PositionLog) -> None:
    """
    Takes in `Particles` and a `PositionLog`.\n
    Returns an updated `PositionLog` containing particles' positions. 
    """
    for particle in particles:
        position_log[particle.id].append(particle.position)
    return position_log


def parse_position_logs(position_logs: PositionLog) -> dict[int: tuple]:
    """
    Takes in `PositionLog` and parses its position lists to pyplot-friendly (xs,ys,zs) tuple.\n
    Example: { 0: [ [10,20,30], [11,21,31], ... ] } -> { 0: ([10,11,...], [20,21,...], [30,31,...]) }
    """
    parsed_logs = dict()
    for id, positions in position_logs.items():
        
        xs, ys, zs = list(), list(), list()
        for x, y, z in positions:
            #TODO: Got to be a better way of doing this.
            xs.append(x)
            ys.append(y)
            zs.append(z)
        parsed_logs[id] = (xs, ys, zs)
    return parsed_logs


def plotter(ax, xyzs: tuple, config_object: Config, **param_dict: dict) -> None:
    """ Takes in an `axes` argument, xyz positions and  """
    if config_object.scatter:
        ax.scatter(*xyzs, s=config_object.marker_size, **param_dict)
    if config_object.lines:
        ax.plot(*xyzs, **param_dict)


def plot_logs(position_logs: PositionLog, config_object: Config) -> None:
    """ Takes in a `PositionLog' and `Config` object, parses it into pyplot-readable tuples, styles and plots it in 3D. """
    parsed_logs = parse_position_logs(position_logs)

    fig = plt.figure(label="Gravity Simulation")
    ax = fig.add_subplot((0,.01,1,1), projection='3d')

    pane_rgba = (.8,.8,.8,.1)
    ax.xaxis.set_pane_color(pane_rgba)
    ax.yaxis.set_pane_color(pane_rgba)
    ax.zaxis.set_pane_color(pane_rgba)

    ax.set_xlabel('x-axis')
    ax.set_ylabel('y-axis')
    ax.set_zlabel('z-axis')

    for id, xyzs in parsed_logs.items():
        plotter(ax, xyzs, config_object, label=f"Particle {id}")

    try:
        plt.show()
    except KeyboardInterrupt:
        #* Inconsistent but occasionally better than nothing.
        print("Closing Plot.")
        plt.close('all')
