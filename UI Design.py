import tkinter as tk
from tkinter import ttk, font

class VaultSyncApp:
    def __init__(self, root):
        self.root = root
        self.root.title("VaultSync - Verification Engine")
        self.root.geometry("1200x800")
        self.root.configure(bg="#f3f4f6")

        # Configure Styles
        self.setup_styles()

        # Layout: Top Navbar
        self.create_navbar()

        # Layout: Main Workspace (Split Screen)
        self.main_frame = tk.Frame(self.root, bg="#f3f4f6")
        self.main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # Split container
        self.paned_window = tk.PanedWindow(self.main_frame, orient=tk.HORIZONTAL, sashwidth=10, bg="#f3f4f6", bd=0)
        self.paned_window.pack(fill="both", expand=True)

        # Left Panel: Chat
        self.chat_panel = self.create_chat_panel(self.paned_window)
        self.paned_window.add(self.chat_panel, width=500)

        # Right Panel: Document Viewer
        self.doc_panel = self.create_doc_panel(self.paned_window)
        self.paned_window.add(self.doc_panel)

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        # Navbar Colors
        style.configure("Navbar.TFrame", background="#0f172a")
        style.configure("Navbar.TLabel", background="#0f172a", foreground="white", font=("Segoe UI", 12, "bold"))
        
        # Badge Style
        style.configure("Badge.TLabel", background="#166534", foreground="#dcfce7", font=("Segoe UI", 8, "bold"), padding=5)

        # Panel Styles
        style.configure("Panel.TFrame", background="white")
        style.configure("Header.TLabel", background="white", foreground="#1f2937", font=("Segoe UI", 14, "bold"))
        style.configure("SubHeader.TLabel", background="white", foreground="#6b7280", font=("Segoe UI", 9))
        
        # Button
        style.configure("Send.TButton", background="#0f172a", foreground="white", font=("Segoe UI", 9, "bold"), borderwidth=0)
        style.map("Send.TButton", background=[("active", "#1e293b")])

    def create_navbar(self):
        navbar = ttk.Frame(self.root, style="Navbar.TFrame", height=60)
        navbar.pack(fill="x", side="top")
        navbar.pack_propagate(False) # Prevent shrinking

        # Logo Container
        logo_frame = tk.Frame(navbar, bg="#0f172a")
        logo_frame.pack(side="left", padx=20)
        
        # Simple Logo using text
        tk.Label(logo_frame, text="Vault", bg="#0f172a", fg="white", font=("Segoe UI", 14, "bold")).pack(side="left")
        tk.Label(logo_frame, text="Sync", bg="#0f172a", fg="#3b82f6", font=("Segoe UI", 14, "bold")).pack(side="left")

        # Compliance Badge
        badge_frame = tk.Frame(navbar, bg="#166534", padx=10, pady=4)
        badge_frame.pack(side="right", padx=20)
        
        # Using a checkmark character
        tk.Label(badge_frame, text="✓ ISO 27001 SECURE", bg="#166534", fg="#dcfce7", font=("Segoe UI", 8, "bold")).pack()

    def create_chat_panel(self, parent):
        frame = ttk.Frame(parent, style="Panel.TFrame")
        
        # Header
        header = tk.Frame(frame, bg="white", padx=20, pady=20)
        header.pack(fill="x")
        tk.Label(header, text="Case File Analysis: Smith v. State", bg="white", fg="#1f2937", font=("Segoe UI", 12, "bold")).pack(anchor="w")
        tk.Label(header, text="Data Source: Local Vault (Air-Gapped)", bg="white", fg="#6b7280", font=("Segoe UI", 9)).pack(anchor="w")
        
        ttk.Separator(frame, orient="horizontal").pack(fill="x")

        # Messages Area
        self.chat_canvas = tk.Canvas(frame, bg="white", highlightthickness=0)
        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=self.chat_canvas.yview)
        self.scrollable_chat_frame = tk.Frame(self.chat_canvas, bg="white", padx=20, pady=20)

        self.scrollable_chat_frame.bind(
            "<Configure>",
            lambda e: self.chat_canvas.configure(scrollregion=self.chat_canvas.bbox("all"))
        )

        self.chat_canvas.create_window((0, 0), window=self.scrollable_chat_frame, anchor="nw", width=460) # approximate width
        self.chat_canvas.configure(yscrollcommand=scrollbar.set)

        self.chat_canvas.pack(side="top", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Add Messages
        self.add_message("Junior Associate", "JA", "#eff6ff", "#1d4ed8", "What was the specific precedent cited regarding the statute of limitations in the 2019 appeal?")
        self.add_message("VaultSync AI", "VS", "#f0fdf4", "#15803d", "In the 2019 appeal, the court referenced Doe v. Dept of Corrections to establish that the statute of limitations is tolled during periods of mental incapacitation.\n\nSpecifically, the defense argued that the plaintiff's hospitalization paused the 3-year limit.", is_bot=True)

        # Input Area
        input_area = tk.Frame(frame, bg="#f9fafb", padx=20, pady=20, bd=1, relief="solid")
        input_area.pack(side="bottom", fill="x")
        
        entry = ttk.Entry(input_area, font=("Segoe UI", 10))
        entry.pack(side="left", fill="x", expand=True, padx=(0, 10), ipady=5)
        entry.insert(0, "Ask a question about your uploaded documents...")
        
        btn = tk.Button(input_area, text="Ask", bg="#0f172a", fg="white", font=("Segoe UI", 9, "bold"), padx=15, pady=5, relief="flat")
        btn.pack(side="right")

        return frame

    def add_message(self, name, initials, bg_color, text_color, message, is_bot=False):
        msg_frame = tk.Frame(self.scrollable_chat_frame, bg="white", pady=10)
        msg_frame.pack(fill="x", anchor="w")

        # Avatar
        avatar = tk.Label(msg_frame, text=initials, bg=bg_color, fg=text_color, font=("Segoe UI", 9, "bold"), width=4, height=2)
        avatar.pack(side="left", anchor="n")

        # Content
        content_frame = tk.Frame(msg_frame, bg="white", padx=10)
        content_frame.pack(side="left", fill="x", expand=True)

        tk.Label(content_frame, text=name, bg="white", fg="#374151", font=("Segoe UI", 9, "bold")).pack(anchor="w")
        msg_label = tk.Label(content_frame, text=message, bg="white", fg="#1f2937", font=("Segoe UI", 10), wraplength=400, justify="left")
        msg_label.pack(anchor="w", pady=(2, 0))

        if is_bot:
            citation_btn = tk.Label(content_frame, text="📄 Source: Appeal_Brief_2019.pdf (Pg 14)", bg="#e0f2fe", fg="#0369a1", font=("Segoe UI", 8, "bold"), padx=5, pady=2, cursor="hand2")
            citation_btn.pack(anchor="w", pady=(8, 0))

    def create_doc_panel(self, parent):
        # Outer container (Dark Grey PDF Reader Style)
        frame = tk.Frame(parent, bg="#525252")
        
        # Header
        header = tk.Frame(frame, bg="#262626", padx=20, pady=12)
        header.pack(fill="x")
        tk.Label(header, text="📄 Appeal_Brief_2019.pdf", bg="#262626", fg="#e5e5e5", font=("Segoe UI", 10)).pack(side="left")
        tk.Label(header, text="Page 14 of 42", bg="#262626", fg="#e5e5e5", font=("Segoe UI", 10)).pack(side="right")

        # Document Viewer Area (Scrollable)
        canvas = tk.Canvas(frame, bg="#525252", highlightthickness=0)
        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=canvas.yview)
        
        # The 'Paper' Page
        page_frame = tk.Frame(canvas, bg="white", padx=40, pady=40)
        
        # Center the page visually
        canvas_window = canvas.create_window((300, 20), window=page_frame, anchor="n", width=600)
        
        # Keep page centered on resize
        def on_configure(event):
            canvas.configure(scrollregion=canvas.bbox("all"))
            canvas.coords(canvas_window, event.width//2, 20)
        
        canvas.bind("<Configure>", on_configure)
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Content of the PDF Page
        self.render_pdf_text(page_frame)

        return frame

    def render_pdf_text(self, parent):
        # Styles for text
        heading_font = font.Font(family="Times New Roman", size=16, weight="bold")
        body_font = font.Font(family="Times New Roman", size=12)
        
        # Heading
        tk.Label(parent, text="IV. Statute of Limitations Argument", bg="white", fg="black", font=heading_font).pack(anchor="w", pady=(0, 20))
        
        # Paragraph 1
        p1 = "The prosecution argues that the filing on June 12, 2019, exceeds the statutory limit by approximately six months. However, under state law, equitable tolling applies when a plaintiff is unable to file due to circumstances beyond their control."
        tk.Label(parent, text=p1, bg="white", fg="#444", font=body_font, wraplength=520, justify="left").pack(anchor="w", pady=(0, 20))

        # HIGHLIGHTED SECTION (The "Magic Highlight")
        highlight_frame = tk.Frame(parent, bg="#fef08a", padx=10, pady=5) # Yellow bg
        highlight_frame.pack(anchor="w", fill="x", pady=(0, 20))
        
        # Left Border imitation using a frame
        border = tk.Frame(highlight_frame, bg="#ca8a04", width=4)
        border.pack(side="left", fill="y", padx=(0, 10))
        
        # Label "Cited by AI"
        tk.Label(highlight_frame, text="Cited by AI", bg="#ca8a04", fg="white", font=("Segoe UI", 7, "bold"), padx=4).place(relx=1.0, x=-5, y=0, anchor="ne")

        p2 = "We rely on the precedent set in Doe v. Dept of Corrections (2015), where the State Supreme Court ruled that involuntary commitment to a mental health facility constitutes a valid tolling period for civil claims. The plaintiff in the current case was hospitalized from Jan 2018 to May 2018, effectively pausing the clock."
        tk.Label(highlight_frame, text=p2, bg="#fef08a", fg="black", font=body_font, wraplength=480, justify="left").pack(side="left", fill="x", anchor="w")

        # Paragraph 3
        p3 = "Therefore, the filing is timely. The lower court erred in dismissing the motion without considering the medical records submitted as Exhibit B."
        tk.Label(parent, text=p3, bg="white", fg="#444", font=body_font, wraplength=520, justify="left").pack(anchor="w")


if __name__ == "__main__":
    root = tk.Tk()
    app = VaultSyncApp(root)
    root.mainloop()