# Learning Experiences

Here's a place I just wanted to write a little about some of the interesting experiences I had writing this program.

## 1. Numerical Integration Methods

When originally writing this, I wanted to 'invent' my own way of deriving the equations of motion using what I knew about Taylor approximations. I saw online that most approximations essentially use a 2nd order approximation — as many equations in Physics do — and sought instead to do one better! This proved to be a pain. To be able to do I'd seem to need a rigorous understanding of vector calculus — which I didn't have.

Throughout these attempts, I ended up struggling with overflow issues and it was incredibly difficult to determine if this was a result of my likely-flawed derivations or some other error elsewhere. I eventually decided to relent and write more typical equations of motion using the [Velocity Verlet](https://en.wikipedia.org/wiki/Verlet_integration#Velocity_Verlet) algorithm. Surely enough, these kinds of issues were resolved.


## 2. Collision Handling

In older versions with the overflow error, I thought one of the problems might be particles actually colliding, distances approaching 0, and accelerations therefore overflowing, so I sought to implement some kind of a collision handling algorithm. Implementing the collision handler wasn't what actually ended up fixing the issue, but seeing now just how frequently these collisions can actually happen, I think it's a valuable addition nonetheless.

In order to avoid introducing even more degrees of freedom in the form of having to specify the radii of each of the particles, I opted for collisions to simply 'merge' the particles together into a single body, with mass and momentum conserved. This led me to encounter the following problem:

### Disjoint set problem

**Given some collection of pairs of colliding particles**, indicated by pairs of integer particle IDs — e.g. `[{1, 2}, {5, 4}]` represents a collision between `1` & `2`, and between `4` & `5` — **group these particles into 'mutual-collision' groups** that represent chains of particles that are, at that instant, colliding with at least one member of that group.

Supposing that collisions of more than 2 particles can happen within the same timestep sounds a bit unlikely but, if I remember correctly, it did prove to be a issue.

Example problem:

Find which groups of particles are colliding with one another.
```
[{15, 7}, {8, 4}, {9, 3}, {1, 2}, {2, 6}, {8, 15}, {5, 14}]
```

## 3. Leapfrogging

When traditionally calculating properties like acceleration, velocity, and position, we'd use Euler integration, and the sequence would go something like this:

1. Start off with the particle's known `current_position` and `current_velocity`.
2. Use just the `current_position` to calculate the `current_acceleration` — gravity doesn't care about velocity.
3. Now, we use all three of the above to calculate the `next_position`.
4. Finally, we use `current_velocity` and `current_acceleration` to calculate `next_velocity`. 

You then assign the `current_` variables with the data from the `next_` ones, and repeat.

However, this process produces compounding errors that ruin simulations like this. This approach can actually be improved upon though with the Velocity Verlet method by what's called '[leapfrogging](https://en.wikipedia.org/wiki/Leapfrog_integration)'. In this approach, steps 1 through 3 are exactly the same as above, but differ at step 4:

4. Use the `current_velocity`, `current_acceleration`, **and** `next_acceleration` to calculate the `next_velocity`.

The issue for me was that originally, I was just keeping track of single `position`, `velocity`, and `acceleration` properties, and this worked perfectly fine for the Euler method. For leapfrog integration however, I had to rewrite everything to keep track of both the current and next states — which proved a mess.

### Older understanding

> Here I've preserved a description of how I originally encountered a this problem, and I don't have the time yet to empathise with what exactly I was saying here and whether it's all just nonsense in the end. I'll come back to it later when refactoring and determine whether I should get rid of this section altogether.

Originally, I created new `next_position`, `next_velocity`, etc. attributes for this, but trying to stitch of all these calculations together in a cylical fashion became an absolute nightmare. I drew a graph representing the ordering of the calculations, and couldn't wrap my head around how I'm supposed to actually accomplish what looked to be a seemingly-impossible ordering with code that's executed sequentially.

![Motion Calculation Graph](/docs/motion_calculations.drawio.png)

I came to realise that I could essentially just try drag around the nodes on the graph, as above, until all of the arrows pointed from left → right and, after doing this, the solutions fell into place.

I did however later encounter a bug in which seemingly random particles were acting as though they were being collided with, at the exact moments that other particles were being collided with, and the issue turned out to be caused by the deletion of particles from a new and updated particles list without deleting the particles from the old particles list -- which again only originated from this leapfrogging.


## 4. Testing Difficulties

Given the nature of this program, it's hard to qualify when exactly it's 'doing a good simulation' besides particles just heading in the right-seeming general direction. Particle paths may look attractive and curve how you'd expect them to, but is it actually accurate? Has I implemented the equations properly? The only real way to test whether it's working as intended is by calculating the energy of the system and --collisions-aside-- ensuring that energy is approximately conserved. Even this however proved to be difficult considering the fundamentally flawed nature of numerical integration and how errors accumulate. So what constitutes a job well done?

![Euler vs Leapfrogging](https://upload.wikimedia.org/wikipedia/commons/a/ac/Euler_leapfrog_comparison.gif)

Well, the wiki page on [leapfrog integration](https://en.wikipedia.org/wiki/Leapfrog_integration#Algorithm) gave me an impression of how the energy is supposed to behave over time for a simulation of this kind, and all I could hope for was that its behaviour roughly resembles what we see in the gif above. By plotting the total energy of the system, and appreciating the 'impact' that collisions will have on it, I hope to see similar results.
