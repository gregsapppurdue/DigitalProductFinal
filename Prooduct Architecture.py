import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch

def create_architecture_diagram():
    fig, ax = plt.subplots(figsize=(14, 9))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 9)
    ax.axis('off')

    # --- COLOR PALETTE ---
    # Distinct colors for zones and components
    c_public_bg = '#f8f9fa'
    c_private_bg = '#e3f2fd'
    c_firewall = '#d32f2f'
    c_component_fill = '#ffffff'
    c_component_edge = '#37474f'
    c_audit = '#fff3e0'      # Orange tint for audit
    c_data = '#e8f5e9'       # Green tint for data
    c_model = '#f3e5f5'      # Purple tint for models
    c_security = '#fffde7'   # Yellow tint for security/gateway

    # --- ZONES ---
    
    # Zone 1: Public Internet / Client Side
    ax.add_patch(FancyBboxPatch((0.5, 0.5), 3, 8, boxstyle="round,pad=0.2,rounding_size=0.2", 
                                facecolor=c_public_bg, edgecolor='#bdbdbd', linestyle='--', zorder=0))
    ax.text(2, 8.2, "Public Zone (Client Side)", ha='center', fontsize=11, fontweight='bold', color='#616161')

    # Zone 2: Secure Private Cloud (The Air Gap)
    ax.add_patch(FancyBboxPatch((4.5, 0.5), 9, 8, boxstyle="round,pad=0.2,rounding_size=0.2", 
                                facecolor=c_private_bg, edgecolor='#1976d2', linestyle='-', zorder=0))
    ax.text(9, 8.2, "Secure Private Cloud (Single Tenant / Air-Gapped)", ha='center', fontsize=11, fontweight='bold', color='#1565c0')

    # --- SUB-ZONES (LAYERS) within Private Cloud ---
    # Just visual groupings using dashed rectangles
    
    # Layer: Security & Gateway
    ax.add_patch(patches.Rectangle((4.8, 4.5), 1.5, 3.5, fill=False, edgecolor='#90caf9', linestyle=':', lw=1))
    ax.text(5.55, 7.8, "Gateway Layer", ha='center', fontsize=8, color='#1565c0')

    # Layer: Processing Core
    ax.add_patch(patches.Rectangle((6.8, 1), 6.4, 7, fill=False, edgecolor='#90caf9', linestyle=':', lw=1))
    ax.text(10, 7.8, "Processing Core", ha='center', fontsize=8, color='#1565c0')

    # --- COMPONENTS helper function ---
    def draw_component(x, y, w, h, text, color=c_component_fill, subtext=None, shape='rect'):
        if shape == 'rect':
            p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.1,rounding_size=0.15", 
                               facecolor=color, edgecolor=c_component_edge, lw=1.5, zorder=5)
        elif shape == 'db': # Cylinder-ish look
            p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.1,rounding_size=0.1", 
                               facecolor=color, edgecolor=c_component_edge, lw=1.5, zorder=5)
            # Add lines to make it look like a DB
            ax.plot([x, x+w+0.2], [y+h+0.1, y+h+0.1], color=c_component_edge, lw=1)
            
        ax.add_patch(p)
        ax.text(x + w/2 + 0.1, y + h/2 + 0.15, text, ha='center', va='center', fontweight='bold', fontsize=9, zorder=6)
        if subtext:
            ax.text(x + w/2 + 0.1, y + h/2 - 0.2, subtext, ha='center', va='center', fontsize=7.5, color='#455a64', zorder=6)

    # 1. CLIENT
    draw_component(1, 5, 2, 1.2, "Legal User", subtext="Web Interface\n(HTTPS)")
    
    # 2. DOCUMENT UPLOAD (Admin)
    draw_component(1, 2, 2, 1, "IT Admin", subtext="Doc Upload")

    # 3. FIREWALL (The Wall)
    ax.add_patch(FancyBboxPatch((4, 0.5), 0.2, 8, boxstyle="round,pad=0,rounding_size=0", 
                                facecolor=c_firewall, edgecolor='none', zorder=4))
    ax.text(4.1, 4.5, "Strict Firewall / WAF", ha='center', va='center', rotation=90, 
            color='white', fontweight='bold', fontsize=10, zorder=6)

    # 4. SECURE GATEWAY
    draw_component(4.9, 5, 1.3, 1.2, "API\nGateway", subtext="AuthZ / TLS", color=c_security)

    # 5. ORCHESTRATOR (The Brain)
    draw_component(7, 5, 1.8, 1.2, "Orchestrator", subtext="RAG Controller", color=c_security)

    # 6. EMBEDDING MODEL
    draw_component(7, 2, 1.8, 1, "Embedding\nModel", subtext="Vectorizes Docs", color=c_model)

    # 7. VECTOR DB
    draw_component(10, 2, 2.5, 1.2, "Vector DB", subtext="Encrypted Client Data", color=c_data, shape='db')

    # 8. GENERATION LLM
    draw_component(10, 5, 2.5, 1.2, "Frozen LLM", subtext="Inference Only\n(No Training)", color=c_model)

    # 9. AUDIT LOGGER
    draw_component(8.5, 7, 3, 0.8, "Immutable Audit Log", subtext="ISO 27001 Compliance Trail", color=c_audit)


    # --- DATA FLOW ARROWS ---
    
    def draw_arrow(x1, y1, x2, y2, color='#546e7a', style='simple', label=None, label_pos=None):
        arrow = patches.FancyArrowPatch((x1, y1), (x2, y2), 
                                        connectionstyle=f"arc3,rad={0.1 if y1!=y2 else 0}", 
                                        color=color, arrowstyle='-|>', mutation_scale=15, lw=1.5, zorder=3)
        ax.add_patch(arrow)
        if label:
            lx = (x1+x2)/2 if not label_pos else label_pos[0]
            ly = (y1+y2)/2 if not label_pos else label_pos[1]
            # White background for text
            t = ax.text(lx, ly, label, ha='center', va='center', fontsize=7, color=color, 
                    bbox=dict(facecolor='white', edgecolor='none', alpha=0.8, pad=0))

    # Flow A: The User Query
    draw_arrow(3.2, 5.6, 4.9, 5.6, label="1. Query")
    draw_arrow(6.4, 5.6, 7.0, 5.6, label="2. Route")
    
    # Flow B: Retrieval
    draw_arrow(7.9, 5.0, 8.2, 2.7, label="3. Semantic\nSearch", color='#1b5e20') # Orch -> Vector
    draw_arrow(11.0, 3.4, 8.8, 5.6, label="4. Context\nRetrieved", color='#1b5e20') # Vector -> Orch (via wrap)
    
    # Actually simpler path for B: Orch -> Embed (query) -> Vector
    # Let's visualize Orch -> LLM with context
    draw_arrow(8.8, 5.6, 10.0, 5.6, label="5. Prompt + Context")
    
    # Flow C: Response
    draw_arrow(11.25, 6.4, 8.8, 6.2, style='arc', color='#1565c0', label="6. Citation\nResponse") # LLM -> Orch
    # Back to user
    # Simplified arrow back
    ax.annotate("", xy=(3.2, 5.4), xytext=(4.9, 5.4), arrowprops=dict(arrowstyle="->", color='#1565c0', lw=1.5))
    
    # Flow D: Document Ingestion (Admin)
    draw_arrow(3.2, 2.5, 6.8, 2.5, label="Upload Docs", color='#757575')
    draw_arrow(8.8, 2.5, 10.0, 2.5, label="Store Vectors", color='#757575')

    # Flow E: Audit
    draw_arrow(7.9, 6.2, 8.5, 7.4, label="Log Action", color='#e65100', style='arc')

    # --- LEGEND / KEY ---
    legend_x = 11
    legend_y = 0.5
    ax.text(legend_x, legend_y + 0.6, "Data Flow Key:", fontweight='bold', fontsize=9)
    ax.text(legend_x, legend_y + 0.3, "→ User Query Flow", color='#546e7a', fontsize=8)
    ax.text(legend_x, legend_y, "→ Admin/Ingest Flow", color='#757575', fontsize=8)

    # Title
    ax.text(7, 0.2, "Figure 3: Enhanced VaultSync Architecture (Logical Air-Gap)", ha='center', fontsize=14, fontweight='bold', color='#263238')

    plt.tight_layout()
    plt.savefig('product_architecture_diagram.png')
    print("Diagram generated as 'product_architecture_diagram.png'")

if __name__ == "__main__":
    create_architecture_diagram()