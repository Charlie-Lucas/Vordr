---
description: "Setup robot simulation in Gazebo or PyBullet"
mode: "robotics"
tools: ['edit', 'search', 'new', 'runCommands', 'archon/*', 'think', 'runTasks']
---

# Setup Robot Simulation

You are setting up a **robot simulation** with physics, kinematics, and control validation.

## Simulation Configuration

**Robot Model**: ${input:robotName}
**Simulator**: ${input:simulator:gazebo|pybullet}
**URDF Location**: `artifacts/${input:robotName}/${input:robotName}.urdf`

## Setup Workflow

### 1. Validate URDF Model

Check URDF structure:
```bash
check_urdf artifacts/${input:robotName}/${input:robotName}.urdf
```

Verify:
- All links defined with proper geometry
- Joints have correct types and limits
- Visual and collision meshes referenced correctly
- Physical properties (mass, inertia) present
- Coordinate frames properly oriented

### 2. Configure Simulation Environment

Create simulation configuration in `src/simulation/config/${input:robotName}_sim.yaml`:

```yaml
robot:
  urdf: "artifacts/${input:robotName}/${input:robotName}.urdf"
  base_link: "base_link"
  
physics:
  gravity: [0, 0, -9.81]
  time_step: 0.001
  solver_iterations: 50
  
environment:
  ground_plane: true
  obstacles: []
  
control:
  update_rate: 100  # Hz
  controllers:
    - type: "velocity"
      joints: ["wheel_left", "wheel_right"]
```

### 3. Create Simulation Launcher

Implement simulation launcher in `src/simulation/launchers/${input:robotName}_launcher.py`:

```python
from simulation.base import SimulationLauncher

class ${input:robotName}Launcher(SimulationLauncher):
    def __init__(self):
        super().__init__("${input:robotName}")
        
    def setup_physics(self):
        # Configure physics parameters
        pass
        
    def spawn_robot(self):
        # Load URDF and spawn in simulation
        pass
        
    def setup_controllers(self):
        # Initialize control interfaces
        pass
```

### 4. Implement Basic Tests

Create simulation tests in `tests/simulation/test_${input:robotName}_sim.py`:

```python
import pytest
from simulation.launchers import ${input:robotName}Launcher

def test_robot_spawns_successfully():
    """Verify robot loads in simulation without errors"""
    sim = ${input:robotName}Launcher()
    sim.spawn_robot()
    assert sim.robot_loaded
    
def test_physics_stability():
    """Verify robot is stable under gravity"""
    sim = ${input:robotName}Launcher()
    sim.spawn_robot()
    
    # Run simulation for 5 seconds
    for _ in range(5000):
        sim.step()
    
    # Check robot didn't fall through floor or explode
    assert sim.get_robot_position()[2] > -0.1
    
def test_joint_control():
    """Verify joints respond to control commands"""
    sim = ${input:robotName}Launcher()
    sim.spawn_robot()
    
    # Send velocity command
    sim.set_joint_velocity("wheel_left", 1.0)
    
    # Step simulation
    for _ in range(100):
        sim.step()
    
    # Verify joint moved
    velocity = sim.get_joint_velocity("wheel_left")
    assert abs(velocity - 1.0) < 0.1
```

### 5. Kinematics Validation

For robots with articulated arms or complex kinematics:

```python
def test_forward_kinematics():
    """Verify FK matches expected end-effector pose"""
    robot = RobotModel("${input:robotName}")
    joint_angles = [0.1, 0.2, 0.3]
    
    ee_pose = robot.forward_kinematics(joint_angles)
    expected_pose = compute_expected_pose(joint_angles)
    
    assert np.allclose(ee_pose, expected_pose, atol=1e-3)

def test_inverse_kinematics():
    """Verify IK can reach target poses"""
    robot = RobotModel("${input:robotName}")
    target_pose = [0.3, 0.2, 0.5, 0, 0, 0]
    
    joint_solution = robot.inverse_kinematics(target_pose)
    assert joint_solution is not None
    
    # Verify FK of solution matches target
    achieved_pose = robot.forward_kinematics(joint_solution)
    assert np.allclose(achieved_pose, target_pose, atol=1e-2)
```

### 6. Launch Simulation

Run the simulation:
```bash
python -m simulation.launchers.${input:robotName}_launcher
```

Interactive controls:
- Keyboard control for testing
- Visualization of robot state
- Real-time physics debugging

## Validation Checklist

Before marking complete:

- [ ] **URDF validated** with check_urdf
- [ ] **Simulation config** created and documented
- [ ] **Launcher implemented** with proper initialization
- [ ] **Physics tests** pass (stability, no explosions)
- [ ] **Joint control** verified working
- [ ] **Kinematics tests** pass (if applicable)
- [ ] **Visualization** working correctly
- [ ] **Performance** acceptable (real-time or faster)
- [ ] **Documentation** created for running simulation

## Common Issues

**Robot falls through floor**:
- Check collision geometry exists
- Verify mass/inertia values are realistic
- Check ground plane collision enabled

**Joints don't move**:
- Verify joint types are correct
- Check joint limits configured
- Ensure controllers are initialized

**Simulation runs too slow**:
- Simplify collision meshes
- Reduce solver iterations
- Increase time step (if stable)
- Enable parallel physics

## Update Archon Task

When simulation is ready:
```
/complete-task
```

Include simulation demo video or screenshots if possible.
