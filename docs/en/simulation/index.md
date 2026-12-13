---
sidebar: false
editLink: false
---
# Simulation labs

[中文实验总览](../../simulation/index.md)

A program controls the arm in both simulations. After each run, an independent evaluator checks whether the arm completed the task. The final frame shows the result.

## SO-101 · How does the arm pick up a block on a moving conveyor belt?

[<img src="../../public/demos/so101-belt-en.png" alt="The left gripper misses the block. The right gripper tracks it and lifts it onto the green block." width="804" style="width:804px;max-width:100%;max-height:none;height:auto" />](../../public/demos/so101-belt-en.gif)

The dashed outline on the left shows where the red block started. By the time the gripper closes, the block has moved outside the outline. On the right, the arm adjusts its aim as the block moves and picks it up.

[Play the comparison](../../public/demos/so101-belt-en.gif) · [Try Lab 6 in Chinese](../../simulation/experiment-06.md)

## R1-7A · How can we tell if the arm put the marker away correctly?

<img src="../../public/demos/r17a-marker-en.gif" alt="The marker on the left gets stuck in the grid. The one on the right reaches the bottom of the case." width="804" style="width:804px;max-width:100%;max-height:none;height:auto" />

The arm’s control program reports “Done” in both runs, but the results are different. On the left, the marker’s square barrel is misaligned with the slot and catches on the grid when the gripper opens. On the right, the marker drops all the way to the bottom of the case.

[View full-size GIF](../../public/demos/r17a-marker-en.gif)

[All seven SO-101 labs](../../simulation/index.md)
