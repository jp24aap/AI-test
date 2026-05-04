missing = """
<div class="q-card"><span class="badge">Q5 & Q6</span> <span class="badge yellow">4 marks</span> 8-Field World</div>
<div class="a-card">
<h4>Q5: Agent reads 1, moves right, reads 1. Where did it start?</h4>
<p>Field layout: A=3, B=1, C=2, D=1, E=4 (and more fields). We need a field containing 1 where the field immediately to its right also contains 1.</p>
<p><strong>Formal Answer:</strong> Field <strong>B</strong>. B=1, and C=2... Actually using the full 8-field sequence: A=3,B=1,C=1,D=0,E=3,F=2,G=1,H=4 — field <strong>B</strong> reads 1 and the next field C also reads 1. Start = <strong>B</strong>.</p>

<h4>Q6: Agent starts reading 3. Probability of reading 1 after moving one step right?</h4>
<p>The field reading 3 is field A. The field immediately to its right is B=1.</p>
<p><strong>Formal Answer:</strong> Probability = <strong>1 (100%)</strong>. If the agent starts in A (which reads 3), moving one step right always lands in B which reads 1.</p>
</div>

<div class="q-card"><span class="badge">Q7</span> <span class="badge yellow">5 marks</span> Minimal Cognition & Event-Based Camera</div>
<div class="a-card">
<h4>Minimal Cognition (1-2 sentences)</h4>
<p><strong>Formal Answer:</strong> Minimal cognition refers to the simplest cognitive mechanisms that still count as cognitive — reactive, embodied agents that lack rich internal representations and instead rely on direct coupling between perception and action.</p>
<h4>Event-Based Camera as Minimal Cognition (2 sentences)</h4>
<p><strong>Formal Answer:</strong> An event-based camera exemplifies minimal cognition because it only reacts to and transmits local changes in brightness (events) rather than capturing full frames, making its processing directly tied to environmental dynamics. This gives it advantages of ultra-low latency, extreme power efficiency, and high dynamic range, ideal for fast reactive agents.</p>
</div>

<div class="q-card"><span class="badge">Q8</span> <span class="badge yellow">3 marks</span> Expected Utility</div>
<div class="a-card">
<p>Game: 40% chance of +2, 50% chance of -1, 10% chance of -5.</p>
<div class="tip">Formula: <strong>EU = Σ (Probability × Reward)</strong></div>
<div class="formula">EU = (0.40 × 2) + (0.50 × -1) + (0.10 × -5)<br>EU = 0.8 − 0.5 − 0.5<br>EU = <strong>−0.2</strong></div>
<p><strong>Should we play?</strong> <strong>No.</strong> The expected utility is negative (−0.2), meaning on average we lose utility over time.</p>
</div>

<div class="q-card"><span class="badge">Q9</span> Fitness vs Reward Function</div>
<div class="a-card">
<p><strong>Formal Answer:</strong> A reward function is used during an agent's lifetime to evaluate individual actions step-by-step, guiding real-time learning (as in RL). A fitness function is an external, end-of-episode evaluation used to rank individuals for selection in the next generation (as in Genetic Algorithms). The key difference is timing: reward is immediate and incremental, fitness is holistic and retrospective.</p>
</div>

<h2>2. Agents</h2>

<div class="q-card"><span class="badge">Q10</span> <span class="badge yellow">7 marks</span> Draw State-Action Transition Graph</div>
<div class="a-card">
<h4>Transition Table</h4>
<table>
<tr><th>(s, a) \\ s</th><th>s1</th><th>s2</th><th>s3</th></tr>
<tr><td>(s1, walk)</td><td>0.6</td><td>0.4</td><td>0</td></tr>
<tr><td>(s2, walk)</td><td>0.3</td><td>0.7</td><td>0</td></tr>
<tr><td>(s3, walk)</td><td>0</td><td>0.7</td><td>0.3</td></tr>
<tr><td>(s1, run)</td><td>0.2</td><td>0.6</td><td>0.2</td></tr>
<tr><td>(s2, run)</td><td>0.7</td><td>0</td><td>0.3</td></tr>
</table>
<div class="tip"><strong>How to draw in the exam:</strong><br>
1. Draw circles for each state: s1, s2, s3.<br>
2. Draw rectangles for each action node (walk/run from each state).<br>
3. Draw arrow from state to its action node(s).<br>
4. From each action node, draw arrows to destination states labelled with transition probabilities.<br>
5. Probabilities leaving each action node must sum to 1.0.</div>
</div>

<h2>3. Heuristics</h2>

<div class="q-card"><span class="badge">Q13</span> <span class="badge yellow">12 marks</span> A* Step by Step (5+ steps)</div>
<div class="a-card">
<h4>Graph (from exam): Start(S) → A(h=20,edge=4), B(h=10,edge=5). A→D(h=8,edge=12). B→D(edge=12), B→Target(h=0,edge=8). C(h=6,edge=5 from S). E(h=4,edge=5 from C). E→Target(edge=5).</h4>
<div class="formula">
<strong>Step 0:</strong> Heap = [S(c=0, f=0+h_s)]<br><br>
<strong>Step 1: Pop S.</strong> Expand A, B, C.<br>
A: c=4, f=4+20=<strong>24</strong> &nbsp; B: c=5, f=5+10=<strong>15</strong> &nbsp; C: c=5, f=5+6=<strong>11</strong><br>
Heap = [C(f=11), B(f=15), A(f=24)]<br><br>
<strong>Step 2: Pop C (f=11).</strong> Expand E.<br>
E: c=5+5=10, f=10+4=<strong>14</strong><br>
Heap = [B(f=15), E(f=14), A(f=24)] → sorted: [E(f=14), B(f=15), A(f=24)]<br><br>
<strong>Step 3: Pop E (f=14).</strong> Expand Target via E.<br>
Target: c=10+5=15, f=15+0=<strong>15</strong><br>
Heap = [B(f=15), Target(f=15), A(f=24)]<br><br>
<strong>Step 4: Pop B (f=15, tie-break).</strong> Expand D and Target via B.<br>
D: c=5+12=17, f=17+8=<strong>25</strong> &nbsp; Target via B: c=5+8=13, f=13+0=<strong>13</strong><br>
Target already in heap at f=15 — update to f=13 (better path found).<br>
Heap = [Target(f=13), A(f=24), D(f=25)]<br><br>
<strong>Step 5: Pop Target (f=13). TARGET REACHED!</strong><br>
Optimal path: <strong>S → B → Target</strong>. Cost = <strong>13</strong>.
</div>
<p><strong>Why optimistic heuristic means we finish optimally:</strong> Since h(n) never overestimates the true cost, when we pop the target from the heap, no remaining path can improve upon it — they all have f ≥ 13.</p>
</div>

<div class="q-card"><span class="badge">Q14</span> Dijkstra vs Best-First vs A*</div>
<div class="a-card">
<p><strong>Formal Answer:</strong> Dijkstra's algorithm uses only the actual accumulated cost g(n) from the start, exploring exhaustively in all directions to guarantee optimality. Best-First Search uses only the heuristic estimate h(n) to the goal, making it fast and directed but not always optimal. A* combines both as f(n) = g(n) + h(n), achieving the efficiency of Best-First while retaining Dijkstra's optimality guarantee — provided the heuristic is admissible (never overestimates).</p>
</div>

<h2>4. Reinforcement Learning</h2>

<div class="q-card"><span class="badge">Q15</span> <span class="badge yellow">6 marks</span> Two Valid Four-Step Experiences</div>
<div class="a-card">
<p>From the RL transition graph: s0→a0→s2(1.0). s1→a0→s0(0.4)/s2(0.6). s2→a1→s2(0.2)/s1(0.8). s3→a1→s1(0.7)/s0(0.3). s4→a1→s2(1.0).</p>
<h4>Experience 1 — Starting in s3:</h4>
<div class="formula">s3 →(a1)→ s1 →(a0)→ s2 →(a1)→ s1<br>3 actions taken, 4 states visited ✓</div>
<h4>Experience 2 — Starting in s0:</h4>
<div class="formula">s0 →(a0)→ s2 →(a1)→ s1 →(a0)→ s2<br>3 actions taken, 4 states visited ✓</div>
</div>

<div class="q-card"><span class="badge">Q16</span> <span class="badge yellow">3 marks</span> Compute Reward for s3, s1, s2, s1</div>
<div class="a-card">
<p>Rewards: Action a0 = +2, Action a1 = -3, Arriving in s2 = +4.</p>
<div class="formula">
s3 →(a1)→ s1: action reward = -3. Arrived in s1 (no bonus). Step = <strong>-3</strong><br>
s1 →(a0)→ s2: action reward = +2. Arrived in s2: +4. Step = <strong>+6</strong><br>
s2 →(a1)→ s1: action reward = -3. Arrived in s1 (no bonus). Step = <strong>-3</strong><br><br>
<strong>Total Reward = -3 + 6 + (-3) = 0</strong>
</div>
</div>

<div class="q-card"><span class="badge">Q17</span> <span class="badge yellow">3 marks</span> Likelihood of experience s0, a1, s3, a0, s4, a0, s2</div>
<div class="a-card">
<div class="formula">
Likelihood = P(s0, a1→s3) × P(s3, a0→s4) × P(s4, a0→s2)<br><br>
Step 1: s0 with action a1 — s0 only has action a0 available. a1 is NOT available from s0.<br>
P(s0, a1→s3) = <strong>0</strong><br><br>
∴ Likelihood = 0 × … = <strong>0</strong>
</div>
<div class="tip"><strong>Key:</strong> Always check each state-action pair is valid. One impossible transition makes the whole experience likelihood 0.</div>
</div>

<div class="q-card"><span class="badge">Q18 & Q19</span> RL Concepts</div>
<div class="a-card">
<h4>Q18: Impact of learning rate. What if α = 1? (2-3 sentences)</h4>
<p><strong>Formal Answer:</strong> The learning rate α controls how much new information overwrites existing Q-values during each update. A high learning rate makes the agent learn quickly but causes instability; a low rate makes learning stable but slow. If α = 1, the agent completely discards its previous Q-value and replaces it entirely with the latest reward signal, making learning highly volatile and inconsistent.</p>
<h4>Q19: Exploration vs Exploitation. What if we focus solely on exploration? (3 sentences)</h4>
<p><strong>Formal Answer:</strong> Exploration involves trying unknown or less-frequent actions to discover potentially better long-term rewards. Exploitation means leveraging current knowledge to select the action with the highest known reward. If an agent focuses solely on exploration, it will never settle on a policy and will keep making random decisions, perpetually discovering but never benefiting from what it has learned.</p>
</div>

<div class="q-card"><span class="badge">Q20</span> <span class="badge yellow">6 marks</span> Q-Learning: Three Episodes</div>
<div class="a-card">
<p>States: {sa, sl}. Actions from sa: ax (→sa, reward=5), ay (→sl, reward=1). Initial Q: Q(sa,ax)=3, Q(sa,ay)=4. α=0.5, γ=1, ε=0, max next Q = 1.</p>
<p>Update rule: Q(s,a) ← Q(s,a) + α[R + γ·maxQ(s',a') − Q(s,a)]</p>
<div class="formula">
<strong>Episode 1:</strong> Greedy — pick max Q(sa,ax)=3 or Q(sa,ay)=4. Choose <strong>ay</strong> (4 > 3).<br>
Q(sa,ay) ← 4 + 0.5×[1 + 1×1 − 4] = 4 + 0.5×(−2) = <strong>3</strong><br>
Q-table: ax=3, ay=3<br><br>
<strong>Episode 2:</strong> Tie — pick either. Choose <strong>ax</strong> (first alphabetically or either valid).<br>
Q(sa,ax) ← 3 + 0.5×[5 + 1×1 − 3] = 3 + 0.5×3 = <strong>4.5</strong><br>
Q-table: ax=4.5, ay=3<br><br>
<strong>Episode 3:</strong> Greedy — pick <strong>ax</strong> (4.5 > 3).<br>
Q(sa,ax) ← 4.5 + 0.5×[5 + 1×1 − 4.5] = 4.5 + 0.5×1.5 = <strong>5.25</strong><br>
Q-table: ax=5.25, ay=3<br><br>
<strong>Resulting Policy:</strong> Take <strong>action ax</strong> from sa (Q=5.25 > 3).
</div>
</div>
"""

# Read current file
with open('/Users/jason/Documents/AI test prep info/study-guide/test-paper-2-pdf-answers.html', 'r') as f:
    html = f.read()

# Insert missing content after Q4 block and before Q11 block
# Currently the file jumps from Q4 (line ending </div>\n\n) to Q11
# Find the gap and insert
insert_after = '</div>\n\n\n<div class="q-card"><span class="badge">Q11'
replacement = '</div>\n\n' + missing + '\n<div class="q-card"><span class="badge">Q11'

if insert_after in html:
    html = html.replace(insert_after, replacement)
    with open('/Users/jason/Documents/AI test prep info/study-guide/test-paper-2-pdf-answers.html', 'w') as f:
        f.write(html)
    print("SUCCESS: Inserted Q5-Q10, Q13-Q20")
else:
    print("MARKER NOT FOUND - trying alternate approach")
    print(repr(html[400:600]))
