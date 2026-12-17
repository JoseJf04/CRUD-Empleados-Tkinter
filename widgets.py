""" Módulo para la definición de clases de elementos CustomTkinter """

import customtkinter as ctk


def _to_font(fnt):
    """Convierte una tupla (family, size, [weight]) en CTkFont."""
    if fnt is None:
        return ctk.CTkFont(family="Segoe UI", size=13)
    if isinstance(fnt, ctk.CTkFont):
        return fnt
    if isinstance(fnt, tuple):
        family = fnt[0] if len(fnt) > 0 else "Segoe UI"
        size = fnt[1] if len(fnt) > 1 else 13
        weight = fnt[2] if len(fnt) > 2 else "normal"
        return ctk.CTkFont(family=family, size=int(size), weight=weight)
    return fnt


class BasicLabel(ctk.CTkLabel):
    def __init__(self, master, r=0, col=0, txt="Label", fnt=None, fclr="Black", **kwargs):
        super().__init__(master, text=txt, font=_to_font(fnt), text_color=fclr, **kwargs)

        self.establish_position(r, col)

    def establish_position(self, r, col):
        self.grid(row=r, column=col, padx=5, pady=5)

    def establish_columnspan(self, include):
        self.grid(columnspan=include)

    def establish_padd(self, x=5, y=10):
        self.grid(padx=x, pady=y)


class BasicEntry(ctk.CTkEntry):
    def __init__(self, master, r=0, col=0, wdth=25, fnt=None, **kwargs):
        super().__init__(master, width=wdth, font=_to_font(fnt), **kwargs)

        self.grid(row=r, column=col, padx=5, pady=10, sticky="ew")

    def establish_position(self, r, col):
        self.grid(row=r, column=col, padx=5, pady=10, sticky="ew")

    def establish_columnspan(self, include):
        self.grid(columnspan=include, sticky="ew")

    def establish_padd(self, x=5, y=10):
        self.grid(padx=x, pady=y)

    def clear_entry(self):
        self.delete(0, "end")

    def insert_value(self, new_value):
        self.clear_entry()
        self.insert(0, new_value)

    def block_entry(self):
        self.configure(state="disabled")

    def unlock_entry(self):
        self.configure(state="normal")


class NumericEntry(ctk.CTkEntry):
    def __init__(self, master, r=0, col=0, wdth=25, fnt=None, **kwargs):
        vcmd = (master.register(self._validate), "%P")
        super().__init__(master, width=wdth, font=_to_font(fnt), validate="key",
                         validatecommand=vcmd, **kwargs)

        self.grid(row=r, column=col, padx=5, pady=10, sticky="ew")

    @staticmethod
    def _validate(P):
        if P == "":
            return True
        if P.count(".") > 1:
            return False
        return all(ch.isdigit() or ch == "." for ch in P)

    def establish_position(self, r, col):
        self.grid(row=r, column=col, padx=5, pady=10, sticky="ew")

    def establish_columnspan(self, include):
        self.grid(columnspan=include, sticky="ew")

    def establish_padd(self, x=5, y=10):
        self.grid(padx=x, pady=y)

    def clear_entry(self):
        self.delete(0, "end")

    def insert_value(self, new_value):
        self.clear_entry()
        self.insert(0, new_value)


class IntEntry(ctk.CTkEntry):
    def __init__(self, master, r=0, col=0, wdth=25, fnt=None, **kwargs):
        vcmd = (master.register(self._validate), "%P")
        super().__init__(master, width=wdth, font=_to_font(fnt), validate="key",
                         validatecommand=vcmd, **kwargs)

        self.grid(row=r, column=col, padx=5, pady=10, sticky="ew")

    @staticmethod
    def _validate(P):
        if P == "":
            return True
        return P.isdigit()

    def establish_position(self, r, col):
        self.grid(row=r, column=col, padx=5, pady=10, sticky="ew")

    def establish_columnspan(self, include):
        self.grid(columnspan=include, sticky="ew")

    def establish_padd(self, x=5, y=10):
        self.grid(padx=x, pady=y)

    def clear_entry(self):
        self.delete(0, "end")

    def insert_value(self, new_value):
        self.clear_entry()
        self.insert(0, new_value)

    def block_entry(self):
        self.configure(state="disabled")

    def unlock_entry(self):
        self.configure(state="normal")


class BasicComboBox(ctk.CTkComboBox):
    def __init__(self, master, r=0, col=0, vals=None, wdth=23, fnt=None, **kwargs):
        if vals is None:
            vals = [""]
        kwargs.setdefault("state", "readonly")
        super().__init__(master, values=vals, width=wdth, font=_to_font(fnt), **kwargs)

        self.valores = vals
        self.set(self.valores[0] if self.valores else "")

        self.grid(row=r, column=col, padx=5, pady=10, sticky="ew")

    def establish_position(self, r, col):
        self.grid(row=r, column=col, padx=5, pady=10, sticky="ew")

    def establish_columnspad(self, include):
        self.grid(columnspan=include, sticky="ew")

    def establish_columnspan(self, include):
        self.grid(columnspan=include, sticky="ew")

    def establish_padd(self, x=5, y=10):
        self.grid(padx=x, pady=y)

    def set_value(self, value):
        self.set(value)

    def restore(self):
        self.set(self.valores[0] if self.valores else "")


class ImmComboBox(BasicComboBox):
    def __init__(self, master, r=0, col=0, vals=None, wdth=23, fnt=None, **kwargs):
        if vals is None:
            vals = [""]
        kwargs.setdefault("state", "readonly")
        super().__init__(master, r=r, col=col, vals=vals, wdth=wdth, fnt=fnt, **kwargs)
        self.configure(state="readonly")


class BasicBtn(ctk.CTkButton):
    def __init__(self, master, r=0, col=0, wdth=18, hght=2, comm=None, txt="button",
                 clr=None, fclr=None, fnt=None, **kwargs):
        style = kwargs.pop("style", "primary")
        style_cfg = kwargs.pop("style_cfg", None)
        if style_cfg is None:
            from ui_theme import BTN_STYLE
            style_cfg = BTN_STYLE.get(style, BTN_STYLE["primary"])

        fg_color = clr if clr is not None else kwargs.pop("fg_color", style_cfg["fg_color"])
        hover_color = kwargs.pop("hover_color", style_cfg["hover_color"])
        text_color = fclr if fclr is not None else kwargs.pop("text_color", "white")
        corner_radius = kwargs.pop("corner_radius", 10)

        super().__init__(
            master, width=wdth, height=hght, command=comm,
            text=txt, fg_color=fg_color, hover_color=hover_color,
            text_color=text_color, corner_radius=corner_radius,
            font=_to_font(fnt if fnt is not None else ("Segoe UI", 14, "bold")),
            **kwargs
        )

        self.grid(row=r, column=col, padx=5, pady=10, sticky="ew")

    def establish_position(self, r, col):
        self.grid(row=r, column=col, padx=5, pady=10, sticky="ew")

    def establish_columnspan(self, include):
        self.grid(columnspan=include, sticky="ew")

    def establish_padd(self, x=5, y=10):
        self.grid(padx=x, pady=y)

    def establish_size(self, wdth=18, hght=2):
        self.configure(width=wdth, height=hght)