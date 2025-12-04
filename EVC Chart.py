import matplotlib.pyplot as plt

def create_improved_evc_chart():
    # Data Setup
    steps = ['MS Copilot\n(Base Price)', 'Audit\nEfficiency', 'Data\nSovereignty', 
             'Integration\nFriction', 'Setup\nCosts', 'VaultSync\n(Total EVC)']
    
    # Values: Base, Positives, Negatives, Final Sum
    values = [52, 150, 20, -15, -10, 0]
    
    # specific value for the final bar (sum of all previous)
    total_evc = 52 + 150 + 20 - 15 - 10
    values[-1] = total_evc

    # Calculate "Bottoms" for the floating bars
    base_values = [0] * len(steps)
    running_total = 0
    
    # Logic to determine where each bar starts/ends
    for i in range(len(values) - 1):
        if i == 0:
            running_total = values[i]
            base_values[i] = 0
        else:
            if values[i] >= 0:
                base_values[i] = running_total
                running_total += values[i]
            else:
                running_total += values[i] # Decrease total
                base_values[i] = running_total # Bar sits on the new lower total

    # Final EVC bar starts at 0
    base_values[-1] = 0

    # Plotting
    fig, ax = plt.subplots(figsize=(12, 7))
    
    # Colors
    colors = ['#1f77b4', '#2ca02c', '#2ca02c', '#d62728', '#d62728', '#ff7f0e']

    # Draw Bars
    for i in range(len(steps)):
        val = values[i]
        bottom = base_values[i]
        
        # Height is absolute value
        height = abs(val)
        
        bar = ax.bar(steps[i], height, bottom=bottom, color=colors[i], 
                     edgecolor='black', width=0.6, zorder=3)

        # Add Labels (Values)
        label_y = bottom + height + 5 if val >= 0 else bottom - 10
        label_txt = f"${val}" if i == len(steps)-1 or i==0 else (f"+${val}" if val>0 else f"-${abs(val)}")
        
        ax.text(steps[i], label_y, label_txt, ha='center', va='center', 
                fontweight='bold', fontsize=10)

        # Draw Connector Lines (The "Waterfall" Lines)
        # Connect top of this bar to the relevant point on the next bar
        if i < len(steps) - 1:
            # Start point: Top of current bar (if pos) or Top (which is base+height) 
            # Actually, we trace the "Running Total" path.
            
            # Current "Step Level" after this bar is processed:
            if i == 0:
                current_level = values[0]
            elif values[i] >= 0:
                current_level = base_values[i] + values[i]
            else:
                current_level = base_values[i] + abs(values[i]) # Top of a negative bar is its previous high point
            
            # Draw line to next bar
            # x_start = i, x_end = i+1
            # y = current_level
            ax.plot([i, i+1], [current_level, current_level], color='gray', 
                    linestyle='--', linewidth=1, zorder=1)

    # Formatting
    ax.set_ylabel('Economic Value ($ per User/Month)', fontsize=11)
    ax.set_title('EVC Waterfall: Why VaultSync is Worth $197', fontsize=14, fontweight='bold', pad=20)
    ax.set_ylim(0, 260) # slight increase for headroom

    # Reference Line for Competitor Price
    ax.axhline(y=52, color='gray', linestyle=':', alpha=0.6)
    ax.text(0.5, 54, 'Competitor Price Anchor ($52)', color='gray', fontsize=9, style='italic')

    # Remove top/right spines
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

    plt.tight_layout()
    plt.savefig('evc_waterfall_chart_improved.png')
    print("Improved chart generated as 'evc_waterfall_chart_improved.png'")

if __name__ == "__main__":
    create_improved_evc_chart()