# Awesome Robot Benchmarks and Tasks

A curated guide to robot tasks, evaluation suites and official results. Covers manipulation, embodied interaction, navigation, locomotion, safety and robotics computing.

**24 curated projects and resources.** Last source review: **2 December 2026**.

Start with the capability you want to measure, then choose a protocol that matches the robot and available observations. A task library, an evaluation harness and a hosted leaderboard serve different roles; the entries below identify those roles. Open-source projects are included across license families, with research-restricted references separated.

A meaningful comparison records the exact revision, task/split, robot/controller, sensors, training data, adaptation budget, seeds and episode limit. Report success or return alongside relevant safety/cost metrics and the number of evaluation trials.

## Contents

- [Manipulation tasks and suites](#manipulation-tasks-and-suites)
- [Embodied household and navigation tasks](#embodied-household-and-navigation-tasks)
- [Control locomotion and safety](#control-locomotion-and-safety)
- [Policy evaluation and transfer protocols](#policy-evaluation-and-transfer-protocols)
- [Physical robot benchmarks](#physical-robot-benchmarks)
- [Robotics computing benchmarks](#robotics-computing-benchmarks)
- [Related research-restricted suites](#related-research-restricted-suites)

## Manipulation tasks and suites

| Project and official guide | What it provides | Availability and conditions |
|---|---|---|
| [LIBERO](https://github.com/Lifelong-Robot-Learning/LIBERO) · [guide](https://github.com/Lifelong-Robot-Learning/LIBERO/blob/master/README.md) | Language-conditioned manipulation and lifelong-learning task suites. | Use the named suite, task order, demonstrations and evaluation seeds. [MIT code](https://github.com/Lifelong-Robot-Learning/LIBERO/blob/master/LICENSE). |
| [Meta-World](https://github.com/Farama-Foundation/Metaworld) · [guide](https://github.com/Farama-Foundation/Metaworld/blob/main/README.md) | Multi-task and meta-learning manipulation environments. | Report the benchmark split and environment version; a different split measures a different setting. [MIT code](https://github.com/Farama-Foundation/Metaworld/blob/main/LICENSE). |
| [ManiSkill](https://github.com/haosulab/ManiSkill) · [guide](https://github.com/haosulab/ManiSkill/blob/main/README.md) | GPU-parallel manipulation tasks, demonstrations and evaluation tooling. | Pin task and control mode; success and episode metrics depend on the task. [Apache-2.0 code](https://github.com/haosulab/ManiSkill/blob/main/LICENSE); assets have separate terms, including CC BY-NC 4.0. |
| [CALVIN](https://github.com/mees/calvin) · [guide](https://github.com/mees/calvin/blob/main/README.md) | Language-conditioned, long-horizon manipulation in a shared tabletop scene. | Use the documented environment split and evaluation chains. [MIT code](https://github.com/mees/calvin/blob/main/LICENSE); retrieve data through the official guide. |
| [RoboCasa365](https://github.com/robocasa/robocasa) · [guide](https://github.com/robocasa/robocasa/blob/main/README.md) | Household and kitchen manipulation tasks with demonstrations. | Record task, scene, object split and controller configuration. [MIT code](https://github.com/robocasa/robocasa/blob/main/LICENSE); follow dataset and asset notices. |
| [RoboTwin](https://github.com/RoboTwin-Platform/RoboTwin) · [guide](https://github.com/RoboTwin-Platform/RoboTwin/blob/main/README.md) | Bimanual manipulation tasks, data generation and policy evaluation. | Use the release-specific task configs and evaluation route. [MIT code](https://github.com/RoboTwin-Platform/RoboTwin/blob/main/LICENSE); consult the official results linked below. |
| [Gymnasium-Robotics](https://github.com/Farama-Foundation/Gymnasium-Robotics) · [guide](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/main/README.md) | Goal-conditioned reaching, manipulation and dexterous-hand environments. | Declare sparse/dense reward, observation mode and success criterion. [MIT code](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/main/LICENSE). |
| [VLABench](https://github.com/OpenMOSS/VLABench) · [guide](https://github.com/OpenMOSS/VLABench/blob/main/README.md) | Language-driven manipulation with evaluation tracks for different generalization questions. | Published evaluation configs and episodes are available; the README also describes planned infrastructure. [MIT code](https://github.com/OpenMOSS/VLABench/blob/main/LICENSE.txt). |
| [robosuite](https://github.com/ARISE-Initiative/robosuite) · [guide](https://github.com/ARISE-Initiative/robosuite/blob/master/README.md) | Reusable manipulation task library and robot/controller configurations. | A task implementation supplies a controlled experiment; define a protocol before comparing scores. [MIT code](https://github.com/ARISE-Initiative/robosuite/blob/master/LICENSE). |

## Embodied household and navigation tasks

| Project and official guide | What it provides | Availability and conditions |
|---|---|---|
| [BEHAVIOR-1K](https://github.com/StanfordVL/BEHAVIOR-1K) · [guide](https://github.com/StanfordVL/BEHAVIOR-1K/blob/main/README.md) | Household activities and the OmniGibson simulation ecosystem. | Use the current monorepo and task documentation; scene/object assets have their own access and license conditions. [MIT source](https://github.com/StanfordVL/BEHAVIOR-1K/blob/main/LICENSE). |
| [Habitat-Lab](https://github.com/facebookresearch/habitat-lab) · [guide](https://github.com/facebookresearch/habitat-lab/blob/main/README.md) | Embodied navigation and rearrangement task, training and evaluation framework. | Specify the challenge/task config, sensor setup and dataset split; scene datasets are separately licensed. [MIT code](https://github.com/facebookresearch/habitat-lab/blob/main/LICENSE). |
| [ALFRED](https://github.com/askforalfred/alfred) · [guide](https://github.com/askforalfred/alfred/blob/master/README.md) | Language instructions grounded in household action sequences in AI2-THOR. | Use the official train/validation/test splits and evaluation procedure. [MIT code](https://github.com/askforalfred/alfred/blob/master/LICENSE); Unity and scene dependencies remain separate. |

## Control locomotion and safety

| Project and official guide | What it provides | Availability and conditions |
|---|---|---|
| [DeepMind Control Suite](https://github.com/google-deepmind/dm_control) · [guide](https://github.com/google-deepmind/dm_control/blob/main/README.md) | Continuous-control tasks and standardized environment interfaces. | Pin task/domain, observation modality, action repeat and episode horizon. [Apache-2.0 code](https://github.com/google-deepmind/dm_control/blob/main/LICENSE). |
| [LocoMuJoCo](https://github.com/robfiras/loco-mujoco) · [guide](https://github.com/robfiras/loco-mujoco/blob/master/README.md) | Imitation-learning tasks and reference motion for locomotion. | Distinguish imitation metrics from task rewards; identify the reference dataset. [MIT code](https://github.com/robfiras/loco-mujoco/blob/master/LICENSE); motion-data terms are separate. |
| [HumanoidBench](https://github.com/carlosferrazza/humanoid-bench) · [guide](https://github.com/carlosferrazza/humanoid-bench/blob/main/README.md) | Whole-body humanoid locomotion and manipulation tasks. | Declare high-level/low-level control and any supplied low-level weights. [MIT code](https://github.com/carlosferrazza/humanoid-bench/blob/main/LICENSE); task-specific dependencies matter. |
| [Safety-Gymnasium](https://github.com/PKU-Alignment/safety-gymnasium) · [guide](https://github.com/PKU-Alignment/safety-gymnasium/blob/main/README.md) | Safe reinforcement-learning environments with reward and constraint costs. | Report both task performance and safety costs under matched budgets. [Apache-2.0 code](https://github.com/PKU-Alignment/safety-gymnasium/blob/main/LICENSE). |
| [safe-control-gym](https://github.com/utiasDSL/safe-control-gym) · [guide](https://github.com/utiasDSL/safe-control-gym/blob/main/README.md) | Control tasks with symbolic dynamics, constraints and disturbances. | Record the model knowledge available to each controller and disturbance conditions. [MIT code](https://github.com/utiasDSL/safe-control-gym/blob/main/LICENSE). |
| [Isaac Lab Arena](https://github.com/isaac-sim/IsaacLab-Arena) · [guide](https://github.com/isaac-sim/IsaacLab-Arena/blob/main/README.md) | Task composition and evaluation infrastructure for embodied policies. | Alpha release: pin a revision and inspect supported task/robot pairs. [Apache-2.0 code](https://github.com/isaac-sim/IsaacLab-Arena/blob/main/LICENSE.md); simulator/assets retain separate terms. |

## Policy evaluation and transfer protocols

| Project and official guide | What it provides | Availability and conditions |
|---|---|---|
| [SimplerEnv](https://github.com/simpler-env/SimplerEnv) · [guide](https://github.com/simpler-env/SimplerEnv/blob/main/README.md) | Simulation-based evaluation of real-robot manipulation policies. | Match embodiment, camera, action processing and visual-matching conditions; simulation results are not physical success rates. [MIT code](https://github.com/simpler-env/SimplerEnv/blob/main/LICENSE). |
| [RoboVerse](https://github.com/RoboVerseOrg/RoboVerse) · [guide](https://github.com/RoboVerseOrg/RoboVerse/blob/main/README.md) | Shared policy evaluation entry, result schema and information-access tiers. | Declare the tier, policy adapter and tested engine/release pair. [Apache-2.0 code](https://github.com/RoboVerseOrg/RoboVerse/blob/main/LICENSE); integration/asset notices apply. |

## Physical robot benchmarks

| Project and official guide | What it provides | Availability and conditions |
|---|---|---|
| [FurnitureBench](https://github.com/clvrai/furniture-bench) · [guide](https://github.com/clvrai/furniture-bench/blob/main/README.md) | Real-world furniture assembly with collection and learning tooling. | Reproduction requires the documented physical setup, task reset procedure and objects. [MIT code](https://github.com/clvrai/furniture-bench/blob/main/LICENSE); dataset and hardware conditions are separate. |
| [Functional Manipulation Benchmark](https://functional-manipulation-benchmark.github.io/) · [dataset guide](https://functional-manipulation-benchmark.github.io/dataset/index.html) | Physical assembly and manipulation tasks with multimodal demonstrations. | Use the publisher’s setup and task definitions. Dataset access is documented separately; do not infer a software or data license from this directory. |

## Robotics computing benchmarks

| Project and official guide | What it provides | Availability and conditions |
|---|---|---|
| [RobotPerf](https://github.com/robotperf/benchmarks) · [guide](https://github.com/robotperf/benchmarks/blob/main/README.md) | Computing-performance measurements for robotics workloads and pipelines. | Measures infrastructure properties such as latency/throughput; it does not rank robot policy competence. [Apache-2.0 source](https://github.com/robotperf/benchmarks/blob/main/LICENSE); workload dependencies have their own notices. |

## Related research-restricted suites

| Project and official guide | What it provides | Availability and conditions |
|---|---|---|
| [RLBench](https://github.com/stepjam/RLBench) · [guide](https://github.com/stepjam/RLBench/blob/master/README.md) | Language-conditioned manipulation tasks built on PyRep and CoppeliaSim. | The inspected [custom license](https://github.com/stepjam/RLBench/blob/master/LICENSE) limits use to noncommercial/internal/academic research. Check the required CoppeliaSim version and its edition terms. |

## Official results and leaderboards

Use upstream protocols and their submission rules. These are source links, not scores reproduced by this directory.

| Resource | Official entry point | How to read it |
|---|---|---|
| RoboTwin | [Leaderboard](https://robotwin-platform.github.io/leaderboard) | Match the task release and evaluation settings before comparing policies. |
| RoboVerse | [Repository evaluation and leaderboard links](https://github.com/RoboVerseOrg/RoboVerse) | Follow the committed result schema, information-access tiers and linked leaderboard. |
| LIBERO | [Evaluation instructions](https://github.com/Lifelong-Robot-Learning/LIBERO) | Keep single-task and lifelong-learning protocols distinct; report the suite and task order. |
| VLABench | [Released tracks and evaluation guide](https://github.com/OpenMOSS/VLABench) | Use the released track configs; announced leaderboard features may still be pending. |

## Choosing a starting point

| Need | Start by inspecting |
|---|---|
| Language-conditioned tabletop manipulation | LIBERO, CALVIN, VLABench |
| Multi-task or meta-learning manipulation | Meta-World, ManiSkill |
| Household and long-horizon activity | RoboCasa365, BEHAVIOR-1K, ALFRED |
| Navigation or rearrangement | Habitat-Lab |
| Whole-body control | HumanoidBench, LocoMuJoCo, DeepMind Control Suite |
| Constraint-aware control | Safety-Gymnasium, safe-control-gym |
| Real robot evaluation | FurnitureBench, Functional Manipulation Benchmark |
| Deployment compute performance | RobotPerf |

## Related directories

[RoboLabs](https://github.com/RoboGoGoGo/RoboLabs) (research labs and startups) · [RoboData](https://github.com/RoboGoGoGo/RoboData) (datasets and formats) · [RoboSim](https://github.com/RoboGoGoGo/RoboSim) (simulation environments) · [RoboModels](https://github.com/RoboGoGoGo/RoboModels) (models and policies) · [RoboHardware](https://github.com/RoboGoGoGo/RoboHardware) (hardware designs) · [RoboTools](https://github.com/RoboGoGoGo/RoboTools) (software tools) · [RoboTeleop](https://github.com/RoboGoGoGo/RoboTeleop) (teleoperation and collection)

## Contributing and review

Suggest an entry or correction through an issue or pull request. Include an official project or repository, a concrete description of the available artifacts, and the upstream license or access conditions. Keep entries in this root README and place them in the most specific section. Useful projects under any open-source license family are welcome; identify restrictions on separate weights, designs, data, assets or dependencies.

This is a curated discovery directory, not a ranking or a claim that every project has been installed or reproduced. Review dates describe source inspection, not runtime testing. Links and release conditions can change; use the upstream release and its notices for your actual setup.

## License

The original directory text is available under the [MIT license](LICENSE). Listed projects, model weights, hardware designs, datasets and other artifacts retain their own licenses.
