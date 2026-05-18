
import customtkinter as ctk
from inference_engine import run_inference


class LaptopRecommendationApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Laptop Recommendation System")
        self.geometry("680x880")
        self.resizable(False, False)
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        self._build_ui()

    # ──────────────────────────────────────────────────────────────
    def _build_ui(self):

        # ── HEADER ────────────────────────────────────────────────
        hdr = ctk.CTkFrame(self, corner_radius=0, fg_color="#080810")
        hdr.pack(fill="x")

        ctk.CTkLabel(
            hdr, text="💻  Laptop Recommendation System",
            font=ctk.CTkFont(family="Courier New", size=22, weight="bold"),
            text_color="#00d4ff"
        ).pack(pady=(22, 3))

        ctk.CTkLabel(
            hdr, text="Систем базиран на знаење  ·  Knowledge Based System",
            font=ctk.CTkFont(size=11), text_color="#445566"
        ).pack(pady=(0, 16))

        # ── SCROLLABLE MAIN AREA ──────────────────────────────────
        outer = ctk.CTkScrollableFrame(
            self, fg_color="#111118",
            corner_radius=16,
            border_width=1,
            border_color="#1e2a3a",
            scrollbar_button_color="#1e3a4a",
            scrollbar_button_hover_color="#0077aa"
        )
        outer.pack(fill="both", expand=True, padx=22, pady=(10, 6))

        ctk.CTkLabel(
            outer, text="Внеси ги твоите барања",
            font=ctk.CTkFont(size=15, weight="bold"),
            text_color="#aabbcc"
        ).pack(anchor="w", padx=24, pady=(18, 6))

        self._divider(outer)

        W = 430

        # Буџет
        self._label(outer, "💰  Буџет")
        self.budget_var = ctk.StringVar(value="Medium")
        self._menu(outer, ["Low", "Medium", "High"], self.budget_var, W)

        # Намена
        self._label(outer, "🎯  Намена")
        self.purpose_var = ctk.StringVar(value="Student")
        self._menu(outer, ["Office", "Student", "Gaming"], self.purpose_var, W)

        # RAM
        self._label(outer, "🧠  RAM Меморија")
        self.ram_var = ctk.StringVar(value="8GB")
        self._menu(outer, ["8GB", "16GB", "32GB"], self.ram_var, W)

        # Процесор
        self._label(outer, "⚙️  Процесор")
        self.processor_var = ctk.StringVar(value="Intel")
        self._menu(outer, ["Intel", "AMD", "Apple M"], self.processor_var, W)

        # Екран
        self._label(outer, "🖥️  Големина на екран")
        self.screen_var = ctk.StringVar(value="15.6 inch")
        self._menu(outer, ["14 inch", "15.6 inch", "17 inch"], self.screen_var, W)

        # ── КОПЧЕ ─────────────────────────────────────────────────
        ctk.CTkButton(
            outer,
            text="🔍  Добиј Препорака",
            command=self._on_recommend,
            width=W, height=50,
            font=ctk.CTkFont(size=16, weight="bold"),
            fg_color="#0077aa",
            hover_color="#00aad4",
            corner_radius=12
        ).pack(pady=(4, 22))

        # ── РЕЗУЛТАТ ──────────────────────────────────────────────
        self._divider(outer)
        self._label(outer, "📋  Препорака")

        res = ctk.CTkFrame(
            outer, fg_color="#0d1117",
            corner_radius=14,
            border_width=1,
            border_color="#1e3a4a"
        )
        res.pack(fill="x", padx=24, pady=(4, 12))

        self.lbl_name = ctk.CTkLabel(
            res, text="—",
            font=ctk.CTkFont(family="Courier New", size=19, weight="bold"),
            text_color="#00d4ff", wraplength=560, justify="left"
        )
        self.lbl_name.pack(anchor="w", padx=18, pady=(16, 2))

        self.lbl_price = ctk.CTkLabel(
            res, text="",
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color="#00cc77", wraplength=560, justify="left"
        )
        self.lbl_price.pack(anchor="w", padx=18, pady=(0, 2))

        self.lbl_specs = ctk.CTkLabel(
            res, text="",
            font=ctk.CTkFont(size=12),
            text_color="#445566", wraplength=560, justify="left"
        )
        self.lbl_specs.pack(anchor="w", padx=18, pady=(0, 4))

        self.lbl_reason = ctk.CTkLabel(
            res,
            text='Избери ги параметрите и кликни "Добиј Препорака".',
            font=ctk.CTkFont(size=13),
            text_color="#7788aa", wraplength=560, justify="left"
        )
        self.lbl_reason.pack(anchor="w", padx=18, pady=(0, 18))

        # Применето правило
        self.lbl_rules = ctk.CTkLabel(
            outer, text="",
            font=ctk.CTkFont(size=11),
            text_color="#2a4455", wraplength=580, justify="left"
        )
        self.lbl_rules.pack(anchor="w", padx=24, pady=(0, 16))

        # ── FOOTER ────────────────────────────────────────────────
        ctk.CTkLabel(
            self,
            text="Knowledge Base  ·  Inference Engine  ·  Output Module",
            font=ctk.CTkFont(size=10), text_color="#1e2a33"
        ).pack(pady=(2, 8))

    # ──────────────────────────────────────────────────────────────
    def _menu(self, parent, values, var, width):
        ctk.CTkOptionMenu(
            parent, values=values, variable=var,
            width=width, height=42,
            font=ctk.CTkFont(size=14),
            fg_color="#181825",
            button_color="#0077aa",
            button_hover_color="#0099cc",
            dropdown_fg_color="#181825",
            dropdown_hover_color="#0077aa",
            text_color="#ddeeff",
        ).pack(pady=(0, 14))

    def _label(self, parent, text: str):
        ctk.CTkLabel(
            parent, text=text,
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color="#556677"
        ).pack(anchor="w", padx=24, pady=(4, 4))

    def _divider(self, parent):
        ctk.CTkFrame(parent, height=1, fg_color="#1e2a3a").pack(
            fill="x", padx=24, pady=(0, 12))

    # ──────────────────────────────────────────────────────────────
    def _on_recommend(self):
        budget    = self.budget_var.get()
        purpose   = self.purpose_var.get()
        ram       = self.ram_var.get()
        processor = self.processor_var.get()
        screen    = self.screen_var.get()

        result = run_inference(budget, purpose, ram, processor, screen)

        self.lbl_name.configure(  text=f"✅  {result['recommendation']}")
        self.lbl_price.configure( text=f"💵  Цена: {result.get('price', 'N/A')}")
        self.lbl_specs.configure( text=f"🔧  {result.get('specs', '')}")
        self.lbl_reason.configure(text=f"💡  {result.get('reason', '')}")

        conds = result.get("conditions", {})
        if conds:
            rule_str = "  ·  ".join(
                f"{k.upper()} = {v}" for k, v in conds.items()
            )
            self.lbl_rules.configure(
                text=f"📌  Правило:  IF  {rule_str}  →  THEN  {result['recommendation']}"
            )
        else:
            self.lbl_rules.configure(
                text="📌  Правило:  DEFAULT — нема точно совпаѓање"
            )


# ══════════════════════════════════════════════════════════════════
#  ENTRY POINT
# ══════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    app = LaptopRecommendationApp()
    app.mainloop()
