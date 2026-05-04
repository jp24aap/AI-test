from graphviz import Digraph

# Create a new directed graph
dot = Digraph(comment='MDP State-Action Transition Graph')
dot.attr(rankdir='LR') # Left-to-Right layout

# 1. Define the States (Circles)
dot.attr('node', shape='circle', style='filled', fillcolor='lightblue')
dot.node('s1', 's1')
dot.node('s2', 's2')
dot.node('s3', 's3')

# 2. Define the Actions (Rectangles)
dot.attr('node', shape='box', style='filled', fillcolor='lightgray', width='0.6', height='0.4')
dot.node('s1_walk', 'walk')
dot.node('s2_walk', 'walk')
dot.node('s3_walk', 'walk')
dot.node('s2_run', 'run')
dot.node('s3_run', 'run')

# 3. Connect States to their available Actions
dot.edge('s1', 's1_walk')
dot.edge('s2', 's2_walk')
dot.edge('s3', 's3_walk')
dot.edge('s2', 's2_run')
dot.edge('s3', 's3_run')

# 4. Connect Actions to destination States (with probabilities)
# From s1 (walk)
dot.edge('s1_walk', 's2', label=' 0.4')
dot.edge('s1_walk', 's3', label=' 0.6')

# From s2 (walk)
dot.edge('s2_walk', 's1', label=' 0.5')
dot.edge('s2_walk', 's3', label=' 0.5')

# From s3 (walk)
dot.edge('s3_walk', 's1', label=' 0.3')
dot.edge('s3_walk', 's2', label=' 0.7')

# From s2 (run)
dot.edge('s2_run', 's2', label=' 0.7')
dot.edge('s2_run', 's3', label=' 0.3')

# From s3 (run)
dot.edge('s3_run', 's2', label=' 0.4')
dot.edge('s3_run', 's3', label=' 0.6')

# Render and save the output as a PNG file
dot.render('mdp_transition_graph', format='png', view=False)
print("Graph successfully generated as 'mdp_transition_graph.png'")
