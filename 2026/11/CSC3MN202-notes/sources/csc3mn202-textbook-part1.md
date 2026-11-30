# Introduction to AI and Machine Learning (CSC3MN202)

**Programme:** B. Sc. Computer Science
**Course Code:** CSC3MN202
**Course Title:** Introduction to AI and Machine Learning
**Type of Course:** Minor
**Semester:** III
**Academic Level:** 200 - 299
**Credits:** 4 (Lecture: 3, Practical: 2)
**Total Hours:** 75

**Pre-requisites:**
1.  Fundamental Mathematics Concepts: Sets
2.  Fundamentals of Python Programming

**Course Summary:** This course provides an introduction to the ideas, techniques, and applications of artificial intelligence (AI). The fundamentals of knowledge representation, machine learning, and problem solving will be taught to the students.

---

## Module I: Introduction to Artificial Intelligence & Problem Solving

**(15 Hours, 12 Marks)**

This module introduces the fundamental concepts of Artificial Intelligence, its history, major domains, and core techniques for solving problems computationally.

### Unit 1: Introduction to AI – Evolution of AI, AI problems, AI Techniques, AI Applications (4 Hrs)

#### What Is Artificial Intelligence?

Artificial intelligence (AI) is a field of study concerned with building computer systems that exhibit intelligent behavior – systems that can adapt to their environments and learn from experience. Although most attempts to define complex and widely used terms precisely are exercises in futility, it is useful to draw at least an approximate boundary around the concept to provide a perspective on the discussion that will follow (Rich, 1983). Artificial Intelligence (AI) is the study of how to make computers do things at which, at the moment, people are better.

What exactly is artificial intelligence? The definition has changed over time, but at its core, AI involves creating machines capable of performing tasks that typically require human intelligence, such as learning, problem-solving, perception, language understanding, and decision-making.

#### Evolution of AI

The field of AI has a rich history, dating back to the mid-20th century. Early work focused on symbolic reasoning, attempting to replicate human thought processes using logic and rules (e.g., Newell & Simon's Logic Theorist). This led to developments in areas like game playing (checkers, chess) and theorem proving. The subsequent decades saw periods of excitement ("AI Springs") fueled by breakthroughs, followed by periods of reduced funding and skepticism ("AI Winters") when overly optimistic predictions were not met.

Key milestones include:
*   **Early Years (1950s-60s):** Birth of AI as a field (Dartmouth Workshop, 1956), development of early programs like Logic Theorist and GPS (General Problem Solver), initial work on perceptrons.
*   **Knowledge-Based Systems (1970s-80s):** Rise of expert systems (e.g., MYCIN for medical diagnosis) that encoded domain-specific knowledge as rules. Emphasis on knowledge representation and reasoning.
*   **Machine Learning Emerges (1980s-90s):** Renewed interest in connectionism (neural networks) with the development of backpropagation. Rise of machine learning algorithms like decision trees (ID3, C4.5). Development of theoretical foundations (PAC learning).
*   **Modern AI (2000s-Present):** Explosion of data ("Big Data") and computational power fuels advances in machine learning, particularly deep learning. Successes in areas like image recognition, natural language processing (NLP), game playing (AlphaGo), and autonomous systems. Statistical approaches become dominant.

#### AI Problems

AI addresses a wide range of problems. Some core categories include:

1.  **Problem Solving & Search:** Finding a sequence of actions to reach a goal state from an initial state (e.g., game playing, route finding, puzzles).
2.  **Knowledge Representation & Reasoning:** How to store knowledge about the world and use it to infer new facts or make decisions (e.g., expert systems, semantic webs).
3.  **Learning:** Enabling systems to improve their performance on a task through experience (covered extensively in later modules).
4.  **Perception:** Enabling systems to interpret sensory input (e.g., computer vision, speech recognition).
5.  **Natural Language Processing (NLP):** Enabling systems to understand and generate human language (e.g., machine translation, chatbots, text summarization).
6.  **Planning:** Devising a sequence of actions to achieve a complex goal, often involving reasoning about time and resources.
7.  **Robotics:** Integrating perception, planning, learning, and action to enable physical agents to operate in the real world.

#### AI Techniques

Various techniques are employed to tackle AI problems:

1.  **Search Algorithms:** Methods for exploring possible solutions in a state space (e.g., Breadth-First Search, Depth-First Search, A*, Heuristic Search). (Rich, 1983, Chapter 2, 3)
2.  **Logic-Based Methods:** Using formal logic (propositional, predicate) for knowledge representation and reasoning (e.g., resolution, theorem proving). (Rich, 1983, Chapter 5)
3.  **Probabilistic Reasoning:** Using probability theory to handle uncertainty (e.g., Bayesian networks). (Alpaydin, 2010, Chapter 3, 16; Rich, 1983, Chapter 6)
4.  **Machine Learning:** Algorithms that learn patterns and models from data (e.g., decision trees, neural networks, support vector machines). (Mitchell, 1997; Alpaydin, 2010)
5.  **Optimization Techniques:** Methods for finding the best solution according to some objective function (e.g., gradient descent, simulated annealing).

#### AI Applications

AI has permeated numerous fields:
*   **Healthcare:** Medical diagnosis, drug discovery, personalized medicine.
*   **Finance:** Fraud detection, algorithmic trading, credit scoring.
*   **Transportation:** Autonomous vehicles, traffic management, route optimization.
*   **Entertainment:** Game playing AI, recommendation systems (movies, music).
*   **E-commerce:** Product recommendations, personalized advertising, customer service chatbots.
*   **Manufacturing:** Predictive maintenance, quality control, robotics automation.
*   **Security:** Intrusion detection, biometric identification.
*   **Science:** Data analysis in fields like astronomy, genomics, climate modeling.

### Unit 2: Various AI Domains (Introduction only) (2 Hrs)

AI is not a monolithic field but encompasses several specialized domains. Here's a brief overview:

*   **Machine Learning (ML):** Focuses on algorithms that allow systems to learn from data without being explicitly programmed. This is a major focus of this course.
*   **Natural Language Processing (NLP):** Deals with the interaction between computers and human language, enabling machines to understand, interpret, and generate text and speech.
*   **Computer Vision:** Enables computers to "see" and interpret visual information from images or videos. Tasks include object recognition, image segmentation, and facial recognition.
*   **Robotics:** Combines AI techniques (perception, planning, learning) with mechanical engineering to create intelligent physical agents (robots) capable of interacting with the environment.
*   **Expert Systems:** AI systems designed to emulate the decision-making ability of a human expert in a specific, narrow domain, typically using a knowledge base and an inference engine.
*   **Planning and Scheduling:** Developing sequences of actions (plans) or allocating resources over time (schedules) to achieve specific goals, often under constraints.
*   **Knowledge Representation and Reasoning (KR&R):** Concerned with how knowledge about the world can be represented formally and how automated reasoning processes can derive new knowledge from existing information.

### Unit 3: Problem Solving Techniques - Search Algorithms, Knowledge representation and reasoning (Concepts only) (3 Hrs)

#### Problem Solving as Search

Many AI problems can be framed as searching for a solution within a defined **state space**.
*   **State:** A configuration of the problem world (e.g., a board configuration in checkers, a specific arrangement of puzzle tiles).
*   **Initial State:** The starting configuration.
*   **Goal State(s):** The desired configuration(s).
*   **Operators/Actions:** Rules that transform one state into another (e.g., legal moves in a game).
*   **Path:** A sequence of states connected by operators.
*   **Solution:** A path from the initial state to a goal state.

The **state space** is the set of all states reachable from the initial state by any sequence of actions. Problem-solving involves searching this space for a solution path. (Rich, 1983, Chapter 2)

**Common Search Strategies (Conceptual Overview):**

*   **Uninformed Search:** Strategies that explore the state space without using any knowledge about the problem domain beyond the state definitions and operators.
    *   *Breadth-First Search (BFS):* Explores level by level. Guaranteed to find the shortest path (in terms of number of steps) if one exists. Can be memory-intensive.
    *   *Depth-First Search (DFS):* Explores as deeply as possible along one path before backtracking. More memory-efficient than BFS but may not find the shortest path and can get stuck in infinite paths.
*   **Informed (Heuristic) Search:** Strategies that use problem-specific knowledge (heuristics) to guide the search towards promising states, often aiming to reduce the search effort.
    *   *Best-First Search:* Expands the node that appears most promising according to a heuristic evaluation function.
    *   *A* Search:* Combines the cost to reach the node (g) and a heuristic estimate of the cost to reach the goal (h) to guide the search (f = g + h). Optimal if the heuristic is admissible (never overestimates the true cost). (Rich, 1983, Chapter 3)

#### Knowledge Representation and Reasoning (KR&R) (Concepts)

AI systems often need to represent knowledge about the world and reason with it.
*   **Knowledge Representation (KR):** The process of formalizing knowledge in a way that a computer system can use. Common KR schemes include:
    *   *Logic (Propositional, Predicate):* Representing facts and rules using logical connectives and quantifiers. (Rich, 1983, Chapter 5)
    *   *Semantic Networks:* Graph-based structures where nodes represent concepts and edges represent relationships between them. (Rich, 1983, Chapter 7)
    *   *Frames:* Data structures representing stereotyped situations, containing slots for specific attributes and their values. (Rich, 1983, Chapter 7)
    *   *Production Rules:* IF-THEN rules representing condition-action pairs, often used in expert systems. (Rich, 1983, Chapter 2)
*   **Reasoning:** The process of manipulating represented knowledge to derive new conclusions, solve problems, or make decisions. Inference mechanisms depend on the KR scheme used (e.g., logical deduction, graph traversal).

### Unit 4: Problem Solving Techniques - Constraint Satisfaction Problems, Game Playing (Concepts only) (3 Hrs)

#### Constraint Satisfaction Problems (CSPs)

Many AI problems involve finding a state or configuration that satisfies a set of constraints.
*   **Variables:** A set of variables {X1, ..., Xn}.
*   **Domains:** Each variable Xi has a domain Di of possible values.
*   **Constraints:** A set of constraints that specify allowable combinations of values for subsets of variables.
*   **Goal:** Find an assignment of values to all variables from their respective domains such that all constraints are satisfied.

**Examples:** Map coloring, scheduling problems, Sudoku.

**Solving CSPs (Conceptual Overview):**
CSPs are typically solved using specialized search algorithms that incorporate constraint propagation (using constraints to reduce the domains of variables) and backtracking search. Techniques include:
*   Backtracking Search
*   Constraint Propagation (e.g., Arc Consistency)
*   Heuristics for variable and value ordering. (Rich, 1983, Chapter 3)

#### Game Playing

Game playing has been a classic AI research area. Games often involve:
*   **Multiple Agents (Players):** Usually two players with opposing goals.
*   **Defined Rules:** Clear rules governing moves and winning conditions.
*   **Search Space:** The tree of possible game states reachable through legal moves.

**Key Concepts:**

*   **Game Tree:** Represents all possible sequences of moves. Nodes are game states, edges are moves.
*   **Minimax Algorithm:** A recursive algorithm for choosing the optimal move in a two-player game, assuming the opponent also plays optimally. It minimizes the maximum possible loss for the player. (Rich, 1983, Chapter 4)
*   **Alpha-Beta Pruning:** An optimization technique for minimax that prunes branches of the game tree that cannot influence the final decision, significantly reducing the search space. (Rich, 1983, Chapter 4)
*   **Evaluation Function:** Used to estimate the desirability of a game state when the full game tree cannot be explored (e.g., in chess). Learning evaluation functions is a key task (as seen in the Checkers example).

### Unit 5: Problem Solving Techniques - Machine Learning, Simulated Annealing (Concepts only) (3 Hrs)

#### Machine Learning in Problem Solving

Machine learning (ML) offers alternative approaches to problem-solving, especially when explicit rules or models are hard to define.
*   **Learning from Experience:** ML systems improve their problem-solving strategies by learning from past data or interactions.
*   **Examples:**
    *   Learning an evaluation function for game playing (like Checkers).
    *   Learning search control rules to guide search algorithms more effectively.
    *   Using Reinforcement Learning (see Module IV) to learn optimal action sequences through trial-and-error.

Machine learning allows systems to automatically discover patterns and strategies that might be missed by human designers, particularly in complex domains. (Mitchell, 1997, Chapter 1; Alpaydin, 2010, Chapter 1)

#### Simulated Annealing (Concept)

Simulated Annealing is a probabilistic optimization technique inspired by the annealing process in metallurgy. It's used for finding a good approximation to the global optimum of a given function in a large search space.
*   **Idea:** Analogous to slowly cooling a material to reach a minimum energy state. Starts with a high "temperature," allowing random moves (even to worse states) to escape local optima. Gradually "cools" the system, reducing the probability of accepting worse moves, eventually settling near a good solution.
*   **Use in AI:** Can be applied to optimization problems arising in search, planning, or learning where the search space is complex and prone to local optima.

---

## Module II: Introduction to Neural Networks

**(8 Hours, 12 Marks)**

This module introduces the basics of Artificial Neural Networks (ANNs), inspired by the structure and function of the human brain. We explore simple models like the perceptron and the foundations of learning in these networks.

### Unit 6: Introduction to Artificial Neural Network (2 Hrs)

Artificial Neural Networks (ANNs) are computational models inspired by the structure and function of biological neural networks in the brain. They consist of interconnected processing units called **neurons** or **nodes**, organized in layers. (Alpaydin, 2010, Chapter 11; Mitchell, 1997, Chapter 4)

**Key Characteristics:**
*   **Parallel Processing:** Information is processed in parallel across many simple units.
*   **Distributed Representation:** Knowledge is often distributed across the network's connections (weights), rather than being stored in specific locations.
*   **Learning from Data:** ANNs learn by adjusting the strengths (**weights**) of the connections between neurons based on training data.
*   **Fault Tolerance:** Performance often degrades gracefully if parts of the network are damaged.

**Why Study ANNs?**
*   **Brain Inspiration:** To understand natural intelligence and potentially replicate its capabilities.
*   **Parallel Computation Paradigm:** Offers a framework for massive parallel computation.
*   **Practical Applications:** Effective for tasks like pattern recognition, classification, regression, and function approximation, especially with complex, high-dimensional data.

### Unit 7: Understanding Brain & Perceptron Model (2 Hrs)

#### Biological Inspiration (Brief Overview)

The brain is composed of billions of neurons connected by synapses. A neuron receives signals from other neurons through its dendrites, integrates these signals in its cell body (soma), and if the total signal exceeds a threshold, it "fires," sending a signal down its axon to other neurons via synapses. Learning is believed to involve changes in the strength of these synaptic connections. (Alpaydin, 2010, Section 11.1.1)

#### The Perceptron Model

The **perceptron** (Rosenblatt, 1962) is one of the earliest and simplest ANN models. (Alpaydin, 2010, Section 11.2; Mitchell, 1997, Chapter 4)
*   **Structure:** Consists of input units, weights associated with each input, and a single output unit. Often includes a **bias** term (an input fixed at +1 with its own weight).
*   **Computation:**
    1.  Calculates a weighted sum of its inputs: $o = \sum_{j=1}^{d} w_j x_j + w_0 = \mathbf{w}^T \mathbf{x}$ (using augmented vectors $\mathbf{w} = [w_0, w_1, ..., w_d]^T$ and $\mathbf{x} = [1, x_1, ..., x_d]^T$).
    2.  Applies an **activation function** (typically a step function or threshold function) to the weighted sum to produce the output: $y = \text{step}(o)$.
        *   Step function: $y = 1$ if $o > \theta$, else $y = 0$ (or -1). Threshold $\theta$ can be absorbed into the bias weight $w_0$.

The perceptron essentially implements a linear discriminant, defining a hyperplane ($ \mathbf{w}^T \mathbf{x} = 0 $) that separates the input space into two classes.

### Unit 8: Single Layer Perceptron Model & Learning in Single layer Perceptron Model (2 Hrs)

A single-layer perceptron consists of one layer of output neurons, each receiving input directly from the input layer.

**Capabilities:**
*   Can learn linearly separable functions (e.g., AND, OR).
*   Cannot learn functions that are not linearly separable (e.g., XOR). (Minsky & Papert, 1969)

**Learning: The Perceptron Training Rule**

The goal is to find a weight vector $\mathbf{w}$ such that the perceptron correctly classifies all training examples. The Perceptron Training Rule iteratively adjusts weights based on misclassified examples: (Mitchell, 1997, Section 4.4)

For each training example $\langle \mathbf{x}, t \rangle$ (where $t$ is the target output):
1.  Compute the perceptron output $o = \text{sgn}(\mathbf{w}^T \mathbf{x})$ (using sign function: +1 or -1).
2.  Update weights: $w_j \leftarrow w_j + \Delta w_j$, where $\Delta w_j = \eta (t - o) x_j$.
    *   $\eta$ is the learning rate (a small positive constant).
    *   Update occurs only if the example is misclassified ($t \neq o$).
    *   The weight update moves the decision boundary to better classify the current example.

**Convergence:** If the training data is linearly separable and $\eta$ is sufficiently small, the Perceptron Training Rule is guaranteed to converge to a weight vector that correctly classifies all training examples.

**Gradient Descent Learning (Delta Rule):**
For perceptrons with continuous activation functions (like the sigmoid) or for regression, gradient descent is used. The update rule minimizes the squared error $E = \frac{1}{2} \sum_{d \in D} (t_d - o_d)^2$. The online update for a single example $\langle \mathbf{x}, t \rangle$ is:
$\Delta w_j = \eta (t - o) x_j$ (for linear units)
$\Delta w_j = \eta (t - o) o(1-o) x_j$ (for sigmoid units, where $o = \text{sigmoid}(\mathbf{w}^T \mathbf{x})$)
This is also known as the **delta rule** or **Widrow-Hoff rule**. (Mitchell, 1997, Section 4.4)

### Unit 9: Multi-Layer Perceptron Model & Learning in Multi-layer Perceptron Model (2 Hrs)

To overcome the limitations of single-layer perceptrons (i.e., inability to represe
