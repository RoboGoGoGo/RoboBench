# Awesome Robot Benchmarks and Tasks

**Website directory:** [Browse on RoboGoGoGo](https://robogogogo.com/resource/robobench/).

A curated guide to robot tasks, evaluation suites and official results. Covers manipulation, embodied interaction, navigation, locomotion, safety and robotics computing.

**29 curated projects and resources.** Baseline source review: **2 December 2026**; new benchmark sources checked **6 December 2026**; RoboColosseum protocol and artifacts checked **7 December 2026**. AXIS-Bench sources checked **24 December 2026**.

Choose a capability, then a protocol matching the robot and observations. Record the exact revision, task/split, robot/controller, sensors, training/adaptation budget, seeds and episode limit. Compare success or return alongside relevant safety/cost metrics and trial counts.

**Availability:** **Tasks** / **Task library** expose environments; **Evaluation** supplies a policy-testing workflow; **Physical setup** requires real hardware. **Alpha** and **Restricted use** identify release or access limits.

**Evaluation tip.** Before comparing policies, fix the benchmark revision, evaluation split and success rule. Report paired wins and losses by task. A higher average can hide a task that stopped working.

## Contents

- [Manipulation tasks and suites](#manipulation-tasks-and-suites)
- [Embodied household and navigation tasks](#embodied-household-and-navigation-tasks)
- [Control, locomotion and safety](#control-locomotion-and-safety)
- [Policy evaluation and transfer protocols](#policy-evaluation-and-transfer-protocols)
  - [RoboDojo paper guide](#robodojo-paper-guide)
  - [RoboDojo leaderboards](#robodojo-leaderboards)
- [Physical robot benchmarks](#physical-robot-benchmarks)
- [Robotics computing benchmarks](#robotics-computing-benchmarks)
- [Related research-restricted suites](#related-research-restricted-suites)
- [Official results and leaderboards](#official-results-and-leaderboards)
- [Choosing a starting point](#choosing-a-starting-point)
- [Related directories](#related-directories)
- [Contributing and review](#contributing-and-review)
- [License](#license)

## Manipulation tasks and suites

| Project | What it provides | Available artifacts and terms |
|---|---|---|
| [FINEST](https://github.com/Awilekong/FINEST) | Precision insertion with controlled clearance, exploratory demonstration generation and wrist force–torque observations. | **Tasks / generation tools** · [MIT code](https://github.com/Awilekong/FINEST/blob/main/LICENSE) · [paper and examples](https://awilekong.github.io/FINEST-Paper/). Reported evaluations start with the part already grasped; the project site still marks its dataset download as forthcoming. |
| [LIBERO](https://github.com/Lifelong-Robot-Learning/LIBERO) | Language-conditioned manipulation and lifelong-learning task suites. | **Tasks** · [MIT code](https://github.com/Lifelong-Robot-Learning/LIBERO/blob/master/LICENSE); single-task and lifelong-learning protocols use different evaluation settings. |
| [Meta-World](https://github.com/Farama-Foundation/Metaworld) | Multi-task and meta-learning manipulation environments. | **Tasks** · [MIT code](https://github.com/Farama-Foundation/Metaworld/blob/main/LICENSE); identify the multi-task/meta-learning split. |
| [ManiSkill](https://github.com/haosulab/ManiSkill) | GPU-parallel manipulation tasks, demonstrations and evaluation tooling. | **Tasks** · [Apache-2.0 code](https://github.com/haosulab/ManiSkill/blob/main/LICENSE); assets include separate CC BY-NC 4.0 terms. |
| [CALVIN](https://github.com/mees/calvin) | Language-conditioned, long-horizon manipulation in a shared tabletop scene. | **Tasks** · [MIT code](https://github.com/mees/calvin/blob/main/LICENSE); specify environment split and instruction-chain protocol. |
| [RoboCasa365](https://github.com/robocasa/robocasa) | Household and kitchen manipulation tasks with demonstrations. | **Tasks** · [MIT code](https://github.com/robocasa/robocasa/blob/main/LICENSE); scene/object assets and datasets have separate notices. |
| [RoboTwin](https://github.com/RoboTwin-Platform/RoboTwin) | Bimanual manipulation tasks, data generation and policy evaluation. | **Tasks** · [MIT code](https://github.com/RoboTwin-Platform/RoboTwin/blob/main/LICENSE); [leaderboard](https://robotwin-platform.github.io/leaderboard) uses release-specific settings. |
| [Gymnasium-Robotics](https://github.com/Farama-Foundation/Gymnasium-Robotics) | Goal-conditioned reaching, manipulation and dexterous-hand environments. | **Tasks** · [MIT code](https://github.com/Farama-Foundation/Gymnasium-Robotics/blob/main/LICENSE); goal/reward variants define different settings. |
| [VLABench](https://github.com/OpenMOSS/VLABench) | Language-driven manipulation with evaluation tracks for different generalization questions. | **Tasks** · [MIT code](https://github.com/OpenMOSS/VLABench/blob/main/LICENSE.txt); evaluation tracks are released; additional infrastructure is announced. |
| [robosuite](https://github.com/ARISE-Initiative/robosuite) | Reusable manipulation task library and robot/controller configurations. | **Task library** · [MIT code](https://github.com/ARISE-Initiative/robosuite/blob/master/LICENSE); define a comparison protocol for the selected task. |

## Embodied household and navigation tasks

| Project | What it provides | Available artifacts and terms |
|---|---|---|
| [BEHAVIOR-1K](https://github.com/StanfordVL/BEHAVIOR-1K) | Household activities and the OmniGibson simulation ecosystem. | **Tasks** · [MIT source](https://github.com/StanfordVL/BEHAVIOR-1K/blob/main/LICENSE); OmniGibson scene/object access and terms are separate. |
| [Habitat-Lab](https://github.com/facebookresearch/habitat-lab) | Embodied navigation and rearrangement task, training and evaluation framework. | **Tasks** · [MIT code](https://github.com/facebookresearch/habitat-lab/blob/main/LICENSE); challenge configs and scene-data terms vary. |
| [ALFRED](https://github.com/askforalfred/alfred) | Language instructions grounded in household action sequences in AI2-THOR. | **Tasks** · [MIT code](https://github.com/askforalfred/alfred/blob/master/LICENSE); AI2-THOR/Unity dependencies have separate terms. |

## Control, locomotion and safety

| Project | What it provides | Available artifacts and terms |
|---|---|---|
| [DeepMind Control Suite](https://github.com/google-deepmind/dm_control) | Continuous-control tasks and standardized environment interfaces. | **Tasks** · [Apache-2.0 code](https://github.com/google-deepmind/dm_control/blob/main/LICENSE); domain/task, action repeat and observation modality define the setting. |
| [LocoMuJoCo](https://github.com/robfiras/loco-mujoco) | Imitation-learning tasks and reference motion for locomotion. | **Tasks** · [MIT code](https://github.com/robfiras/loco-mujoco/blob/master/LICENSE); motion-data terms and reference trajectories are separate. |
| [HumanoidBench](https://github.com/carlosferrazza/humanoid-bench) | Whole-body humanoid locomotion and manipulation tasks. | **Tasks** · [MIT code](https://github.com/carlosferrazza/humanoid-bench/blob/main/LICENSE); declare any supplied low-level policy weights. |
| [Safety-Gymnasium](https://github.com/PKU-Alignment/safety-gymnasium) | Safe reinforcement-learning environments with reward and constraint costs. | **Tasks** · [Apache-2.0 code](https://github.com/PKU-Alignment/safety-gymnasium/blob/main/LICENSE); report constraint cost alongside task performance. |
| [safe-control-gym](https://github.com/utiasDSL/safe-control-gym) | Control tasks with symbolic dynamics, constraints and disturbances. | **Tasks** · [MIT code](https://github.com/utiasDSL/safe-control-gym/blob/main/LICENSE); declare controller model knowledge and disturbances. |
| [Isaac Lab Arena](https://github.com/isaac-sim/IsaacLab-Arena) | Task composition and evaluation infrastructure for embodied policies. | **Evaluation** · **Alpha** · [Apache-2.0 code](https://github.com/isaac-sim/IsaacLab-Arena/blob/main/LICENSE.md); backend and asset terms are separate. |

## Policy evaluation and transfer protocols

| Project | What it provides | Available artifacts and terms |
|---|---|---|
| [AXIS-Bench](https://axis-bench.github.io/) | Compare weighting, filtering and quality tags during vision-language-action pretraining on AXIS Robotics demonstrations. Measure performance after fine-tuning on 24 target tasks. | **Evaluation** · [Apache-2.0 code](https://github.com/axis-bench/axis-bench) · [paper](https://arxiv.org/abs/2610.18869) · [CC BY 4.0 pretraining corpus](https://huggingface.co/datasets/axisrobotics/qvla-v1-corpus). Check each checkpoint and dataset separately. |
| [RoboDojo](https://github.com/RoboDojo-Benchmark/RoboDojo) | 42 simulation tasks test generalization, memory, precision, long sequences and open-vocabulary instructions. A separate suite covers 18 physical tasks across three robot platforms. | **Evaluation / physical setup** · [Paper](https://arxiv.org/abs/2607.04434v3) · [Reading guide](#robodojo-paper-guide) · [MIT code](https://github.com/RoboDojo-Benchmark/RoboDojo/blob/main/LICENSE) · [Protocol](https://robodojo-benchmark.com/leaderboard/protocol) |
| [SimplerEnv](https://github.com/simpler-env/SimplerEnv) | Simulation-based evaluation of real-robot manipulation policies. | **Evaluation** · [MIT code](https://github.com/simpler-env/SimplerEnv/blob/main/LICENSE); visual-matching conditions matter; simulation scores do not establish physical success. |
| [RoboVerse](https://github.com/RoboVerseOrg/RoboVerse) | Shared policy evaluation entry, result schema and information-access tiers. | **Evaluation** · [Apache-2.0 code](https://github.com/RoboVerseOrg/RoboVerse/blob/main/LICENSE); record information-access tier and supported engine/release pair. |

### RoboDojo paper guide

**Tianxing Chen et al.** · [RoboDojo: A Unified Sim-and-Real Benchmark for Comprehensive Evaluation of Generalist Robot Manipulation Policies](https://arxiv.org/abs/2607.04434v3) · Revised 8 July 2026 · Reviewed 22 December 2026

Can a robot pick the right object after the example has disappeared? In one conveyor task, the robot sees an object pass out of view. It must remember the category and pick a matching item from a later group. A failed pick could reflect a lost memory, a wrong choice or a missed grasp. Check which object the robot reached for before interpreting the final outcome.

[Table 1 in the paper](https://arxiv.org/html/2607.04434v3#S5.T1) shows why the breakdown matters. In the July simulation results, Hy-Embodied-0.5-VLA averaged 8.80% success. It reached 14.92% on long sequences and 0.58% on open-vocabulary tasks. When evaluating a policy update, check which capabilities improved and which regressed. Read the progress score and the percentage of completed tasks separately.

[AXIS Robotics’ analysis](https://axisrobotics.ai/guides/can-llms-control-robots) discusses an example from the [Astra evaluation, Table 2](https://arxiv.org/html/2609.24170v2). In simulation, GPT-6 Astra succeeded on 60% of push_T attempts and none of its tube insertions. DM0.5 reached 59.3% on tube insertion. These results belong to the RoboDojo study, separate from AXIS-Bench.

The team uses XPolicyLab to run policies in both settings. The physical tasks differ from the simulated ones, so subtracting the two averages cannot tell you how much performance a policy loses when moving to hardware.

[Evaluation code](https://github.com/RoboDojo-Benchmark/RoboDojo) · [Project and task examples](https://robodojo-benchmark.com/) · [Current leaderboard](https://robodojo-benchmark.com/leaderboard#robodojo)

### RoboDojo leaderboards

Choose **Score** to compare progress or **SR** to compare how often robots finish. The order can change when you switch metrics. The [official protocol](https://robodojo-benchmark.com/leaderboard/protocol) explains how to check whether an entry is still awaiting verification.

| Official view | What to compare |
|---|---|
| [Sim · main leaderboard](https://robodojo-benchmark.com/leaderboard#robodojo) | The full average covers five capabilities. The adjacent average excludes Open. Agent rows here carry no rank. |
| [RealWorld](https://robodojo-benchmark.com/leaderboard#realworld) | Compare the same robot across policies. The overall average can hide large differences between ARX X5, Piper and Piper X. |
| [Agent](https://robodojo-benchmark.com/leaderboard#agent) | Four capabilities count equally, excluding Open. Use Separate mode to keep entries with documented rule deviations (*) out of the main ranking. |
| [Generalization](https://robodojo-benchmark.com/leaderboard#generalization) | Compare Gen-Std with Gen-Rand for the same model to see how it handles randomized scenes. |
| [Per-task details](https://robodojo-benchmark.com/leaderboard#per-task) | Inspect individual tasks to see where a change in the average came from. |

## Physical robot benchmarks

| Project | What it provides | Available artifacts and terms |
|---|---|---|
| [RoboColosseum](https://github.com/RoboColosseum/RoboColosseum) | Physical robot evaluation with separate Open (paired preference) and Fine-tune (shared demonstration budget) tracks. | **Public protocol / physical setup** · [protocol guide](https://huggingface.co/docs/lerobot/main/en/robocolosseum) · [Apache-2.0 rollout data](https://huggingface.co/datasets/RoboColosseum/RoboColosseum-25K). Hardware/evaluation access is separate. No root license was found in the inspected [client repository](https://github.com/RoboColosseum/robocolosseum-client); verify code reuse terms. |
| [RoboSynChallenge](https://github.com/EDEM-AI/RoboSynChallenge) | Synthetic-data learning with simulation qualification and standardized physical bimanual evaluation. | **Evaluation / physical setup** · [Apache-2.0 code](https://github.com/EDEM-AI/RoboSynChallenge/blob/main/LICENSE) · [official benchmark](https://robosyn-bench.net/). Match the challenge task, training-data condition and physical protocol; code and dataset terms are separate. |
| [FurnitureBench](https://github.com/clvrai/furniture-bench) | Real-world furniture assembly with collection and learning tooling. | **Physical setup** · [MIT code](https://github.com/clvrai/furniture-bench/blob/main/LICENSE); hardware, reset procedure and data terms are separate. |
| [Functional Manipulation Benchmark](https://functional-manipulation-benchmark.github.io/) | Physical assembly and manipulation tasks with multimodal demonstrations. | **Physical setup** · [task and data guide](https://functional-manipulation-benchmark.github.io/dataset/index.html); verify artifact-specific reuse terms. |

## Robotics computing benchmarks

| Project | What it provides | Available artifacts and terms |
|---|---|---|
| [RobotPerf](https://github.com/robotperf/benchmarks) | Computing-performance measurements for robotics workloads and pipelines. | **Computing benchmark** · [Apache-2.0 source](https://github.com/robotperf/benchmarks/blob/main/LICENSE); measures pipeline performance rather than policy success. |

## Related research-restricted suites

| Project | What it provides | Available artifacts and terms |
|---|---|---|
| [RLBench](https://github.com/stepjam/RLBench) | Language-conditioned manipulation tasks built on PyRep and CoppeliaSim. | **Restricted use** · [custom license](https://github.com/stepjam/RLBench/blob/master/LICENSE) for noncommercial/internal/academic research; CoppeliaSim edition/version terms also apply. |

## Official results and leaderboards

Browse the [interactive leaderboard directory](https://robogogogo.com/resource/robobench/leaderboards/) or use the [machine-readable directory](data/leaderboards.json). See [curation and validation instructions](data/README.md).

Use upstream protocols and their submission rules. These are source links, not scores reproduced by this directory.

| Resource | Official entry point | How to read it |
|---|---|---|
| RoboDojo | [Main leaderboard](https://robodojo-benchmark.com/leaderboard#robodojo) · [Guide to all views](#robodojo-leaderboards) | Match the track, metric and included capabilities. |
| RoboSynChallenge | [RoboSynChallenge results](https://edem-ai.github.io/robosynchallenge.github.io/#/leaderboard) | Read simulation qualification and physical performance separately. |
| RoboColosseum | [Leaderboard](https://robocolosseum.ai/leaderboard) · [track definitions](https://github.com/RoboColosseum/RoboColosseum) | Keep paired human preferences separate from fixed-budget fine-tuning results; compare the same robot, task and track. |
| RoboTwin | [Leaderboard](https://robotwin-platform.github.io/leaderboard) | Match the task release and evaluation settings before comparing policies. |
| RoboVerse | [Repository evaluation and leaderboard links](https://github.com/RoboVerseOrg/RoboVerse) | Follow the committed result schema, information-access tiers and linked leaderboard. |
| LIBERO | [Evaluation instructions](https://github.com/Lifelong-Robot-Learning/LIBERO) | Keep single-task and lifelong-learning protocols distinct; report the suite and task order. |
| VLABench | [Released tracks and evaluation guide](https://github.com/OpenMOSS/VLABench) | Use the released track configs; announced leaderboard features may still be pending. |

## Choosing a starting point

| Need | Start by inspecting |
|---|---|
| Language-conditioned tabletop manipulation | LIBERO, CALVIN, VLABench |
| Multi-task or meta-learning manipulation | Meta-World, ManiSkill |
| Diagnosing manipulation failures by capability | [RoboDojo](#robodojo-paper-guide) |
| Household and long-horizon activity | RoboCasa365, BEHAVIOR-1K, ALFRED |
| Navigation or rearrangement | Habitat-Lab |
| Whole-body control | HumanoidBench, LocoMuJoCo, DeepMind Control Suite |
| Constraint-aware control | Safety-Gymnasium, safe-control-gym |
| Real robot evaluation | FurnitureBench, Functional Manipulation Benchmark |
| Deployment compute performance | RobotPerf |

## Related directories

[RoboLabs](https://github.com/RoboGoGoGo/RoboLabs) (research labs and startups) · [RoboData](https://github.com/RoboGoGoGo/RoboData) (datasets and formats) · [RoboSim](https://github.com/RoboGoGoGo/RoboSim) (simulation environments) · [RoboModels](https://github.com/RoboGoGoGo/RoboModels) (models and policies) · [RoboHardware](https://github.com/RoboGoGoGo/RoboHardware) (hardware designs) · [RoboTools](https://github.com/RoboGoGoGo/RoboTools) (software tools) · [RoboTeleop](https://github.com/RoboGoGoGo/RoboTeleop) (teleoperation and collection)

## Contributing and review

Suggest additions or corrections through an issue or pull request. Include the official source, available artifacts, upstream license/access conditions and the most specific category. Keep entries in this root README; projects across open-source license families are welcome. Label restrictions on separate weights, designs, data, assets or dependencies.

The review date records source inspection. Entries are discovery resources, not rankings or reproduced results. Check the selected upstream release and its notices before use.

## License

The original directory text is available under the [MIT license](LICENSE). Listed projects, model weights, hardware designs, datasets and other artifacts retain their own licenses.

## Licensing of original work

Original software is available under [Apache-2.0](LICENSE-APACHE); original
documentation and media are available under [CC BY 4.0](LICENSE-CONTENT).
See [LICENSING.md](LICENSING.md) for scope, existing licenses and third-party
exceptions.
