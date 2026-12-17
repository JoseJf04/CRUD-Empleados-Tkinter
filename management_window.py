"""Ventana para la gestion de personal"""

import customtkinter as ctk
import widgets as wgt
import ui_theme
from ui_theme import (
    TITLE,
    SECTION,
    LABEL,
    INPUT,
    BUTTON,
    PRIMARY,
    SUCCESS,
    WARNING,
    DANGER,
    TEXT,
    TEXT_MUTED,
    SURFACE,
    APP_BG,
    CORNER_R,
    MIN_W,
    MIN_H,
    BTN_STYLE,
)
from tkinter import messagebox
import db_module
import querys
import utils


class ManagementWindow:
    def __init__(self, root):
        # Creacion de la ventana
        self.wn = root
        self.wn.title("Gestion de Personal")
        self.wn.geometry(f"{MIN_W}x{MIN_H}")
        self.wn.minsize(MIN_W, MIN_H)

        # Configurar pesos de grilla de la ventana principal
        self.wn.grid_columnconfigure(0, weight=1)
        self.wn.grid_rowconfigure(0, weight=0)  # header
        self.wn.grid_rowconfigure(1, weight=1)  # contenido expande
        self.wn.grid_rowconfigure(2, weight=0)  # footer (botones)

        # Header con titulo y subtitulo
        self.frame_header = ctk.CTkFrame(self.wn, fg_color=APP_BG, corner_radius=CORNER_R)
        self.frame_header.grid(row=0, column=0, sticky="ew", padx=ui_theme.PAD, pady=(ui_theme.PAD, 0))
        self.frame_header.grid_columnconfigure(0, weight=1)
        self.header_title = ctk.CTkLabel(self.frame_header, text="Gestion de Personal", font=TITLE, text_color=TEXT)
        self.header_title.grid(row=0, column=0, pady=(ui_theme.PAD, 0))
        self.header_subtitle = ctk.CTkLabel(self.frame_header, text="Gestion de empleados", font=SECTION, text_color=TEXT_MUTED)
        self.header_subtitle.grid(row=1, column=0, pady=(0, ui_theme.PAD))

        # Frame principal con formulario y botones 
        self.main_frame = ctk.CTkFrame(self.wn, fg_color=APP_BG, corner_radius=CORNER_R)
        self.main_frame.grid(row=1, column=0, sticky="nsew", padx=ui_theme.PAD, pady=ui_theme.PAD)
        self.main_frame.grid_columnconfigure(0, weight=1)
        self.main_frame.grid_rowconfigure(0, weight=1)  # formulario expande
        self.main_frame.grid_rowconfigure(1, weight=0)  # botones fijos abajo


        # ===== FORMULARIO GESTION =====

        # Frame formulario scrollable (expande verticalmente)
        self.frame_form = ctk.CTkScrollableFrame(self.main_frame, fg_color=SURFACE, corner_radius=CORNER_R)
        self.frame_form.grid(row=0, column=0, sticky="nsew", padx=ui_theme.PAD, pady=(ui_theme.PAD, ui_theme.GAP))
        # Columnas del formulario: label (col 0), entry (col 1 con peso)
        self.frame_form.grid_columnconfigure(0, weight=0)
        self.frame_form.grid_columnconfigure(1, weight=1)

        # Secciones y campos del formulario
        row = 0

        self.label_ci = wgt.BasicLabel(self.frame_form, r=row, col=0, txt="Cedula idt:", fnt=LABEL, fclr=TEXT_MUTED)
        self.text_ci = wgt.IntEntry(self.frame_form, r=row, col=1, fnt=INPUT)
        row += 1

        self.label_name = wgt.BasicLabel(self.frame_form, r=row, col=0, txt="Nombres:", fnt=LABEL, fclr=TEXT_MUTED)
        self.text_name = wgt.BasicEntry(self.frame_form, r=row, col=1, fnt=INPUT)
        self.text_name.insert_value("")
        row += 1

        self.label_lastname = wgt.BasicLabel(self.frame_form, r=row, col=0, txt="Apellidos:", fnt=LABEL, fclr=TEXT_MUTED)
        self.text_lastname = wgt.BasicEntry(self.frame_form, r=row, col=1, fnt=INPUT)
        self.text_lastname.insert_value("")
        row += 1

        self.label_age = wgt.BasicLabel(self.frame_form, r=row, col=0, txt="Edad:", fnt=LABEL, fclr=TEXT_MUTED)
        self.text_age = wgt.IntEntry(self.frame_form, r=row, col=1, fnt=INPUT)
        row += 1

        self.label_gender = wgt.BasicLabel(self.frame_form, r=row, col=0, txt="Sexo:", fnt=LABEL, fclr=TEXT_MUTED)
        self.combo_gender = wgt.ImmComboBox(self.frame_form, r=row, col=1, vals=["Seleccionar sexo", "Masculino", "Femenino"])
        row += 1

        # Separador: Datos de contacto
        self.frame_section_contacto = ctk.CTkFrame(self.frame_form, fg_color=SURFACE)
        self.frame_section_contacto.grid(row=row, column=0, columnspan=2, sticky="ew", pady=(ui_theme.GAP, 0))
        self.frame_section_contacto.grid_columnconfigure(0, weight=1)
        self.lbl_section_contacto = ctk.CTkLabel(self.frame_section_contacto, text="Datos de contacto", font=SECTION, text_color=TEXT)
        self.lbl_section_contacto.grid(row=0, column=0, sticky="w", padx=ui_theme.PAD, pady=ui_theme.PAD)
        row += 1

        self.label_email = wgt.BasicLabel(self.frame_form, r=row, col=0, txt="Correo:", fnt=LABEL, fclr=TEXT_MUTED)
        self.text_email = wgt.BasicEntry(self.frame_form, r=row, col=1, fnt=INPUT)
        row += 1

        self.label_direction = wgt.BasicLabel(self.frame_form, r=row, col=0, txt="Direccion:", fnt=LABEL, fclr=TEXT_MUTED)
        self.text_direction = wgt.BasicEntry(self.frame_form, r=row, col=1, fnt=INPUT)
        row += 1

        # Separador: Datos laborales
        self.frame_section_laboral = ctk.CTkFrame(self.frame_form, fg_color=SURFACE)
        self.frame_section_laboral.grid(row=row, column=0, columnspan=2, sticky="ew", pady=(ui_theme.GAP, 0))
        self.frame_section_laboral.grid_columnconfigure(0, weight=1)
        self.lbl_section_laboral = ctk.CTkLabel(self.frame_section_laboral, text="Datos laborales", font=SECTION, text_color=TEXT)
        self.lbl_section_laboral.grid(row=0, column=0, sticky="w", padx=ui_theme.PAD, pady=ui_theme.PAD)
        row += 1

        self.label_workstation = wgt.BasicLabel(self.frame_form, r=row, col=0, txt="Cargo en la empresa:", fnt=LABEL, fclr=TEXT_MUTED)
        self.combo_workstation = wgt.ImmComboBox(self.frame_form, r=row, col=1, vals=["Cargo en la empresa", "Director", "Coordinador", "Analista"])
        row += 1

        self.label_marital_status = wgt.BasicLabel(self.frame_form, r=row, col=0, txt="Estado civil:", fnt=LABEL, fclr=TEXT_MUTED)
        self.combo_marital_status = wgt.ImmComboBox(self.frame_form, r=row, col=1, vals=["Estado civil", "Soltero(@)", "Casado(@)"])
        row += 1

        self.label_salary = wgt.BasicLabel(self.frame_form, r=row, col=0, txt="Sueldo B:", fnt=LABEL, fclr=TEXT_MUTED)
        self.text_salary = wgt.NumericEntry(self.frame_form, r=row, col=1, fnt=INPUT)
        row += 1

        self.label_status = wgt.BasicLabel(self.frame_form, r=row, col=0, txt="Estatus operativo:", fnt=LABEL, fclr=TEXT_MUTED)
        self.combo_status = wgt.ImmComboBox(self.frame_form, r=row, col=1, vals=["Estatus operativo", "Activo", "Inactivo"])

        # Frame botones (fila 1 del main_frame)
        self.frame_btn_gestion = ctk.CTkFrame(self.main_frame, fg_color=SURFACE)
        self.frame_btn_gestion.grid(row=1, column=0, sticky="ew", padx=ui_theme.PAD, pady=(0, ui_theme.PAD))
        for i in range(4):
            self.frame_btn_gestion.grid_columnconfigure(i, weight=1)
        self.Btn_regisrar = wgt.BasicBtn(self.frame_btn_gestion, r=0, col=0, txt="Registrar", comm=self.register_empl, style="primary")
        self.Btn_regisrar.establish_size(wdth=18)
        self.Btn_consultar = wgt.BasicBtn(self.frame_btn_gestion, r=0, col=1, txt="Consultar", comm=self.consult_empl, style="success")
        self.Btn_consultar.establish_size(wdth=18)
        self.Btn_actualizar = wgt.BasicBtn(self.frame_btn_gestion, r=0, col=2, txt="Actualizar", comm=self.update_empl, style="warning")
        self.Btn_actualizar.establish_size(wdth=18)
        self.Btn_eliminar = wgt.BasicBtn(self.frame_btn_gestion, r=0, col=3, txt="Eliminar", comm=self.delete_empl, style="danger")
        self.Btn_eliminar.establish_size(wdth=18)


    # Metodos de la ventana de gestion

    def get_ci_entry(self):
        ci = self.text_ci.get()
        return ci

    def get_data_entrys(self):
        name = self.text_name.get()
        l_nm = self.text_lastname.get()
        age = self.text_age.get()
        email = self.text_email.get()
        dir = self.text_direction.get()
        basic_s = self.text_salary.get()

        sex = self.combo_gender.get()
        post = self.combo_workstation.get()
        m_status = self.combo_marital_status.get()
        status = self.combo_status.get()

        return name, l_nm, sex, age, email, dir, post, m_status, basic_s, status

    def clean_data_entries(self):
        self.text_ci.clear_entry()
        self.text_name.clear_entry()
        self.text_lastname.clear_entry()
        self.text_age.clear_entry()
        self.text_email.clear_entry()
        self.text_direction.clear_entry()
        self.text_salary.clear_entry()

        self.combo_gender.restore()
        self.combo_workstation.restore()
        self.combo_status.restore()
        self.combo_marital_status.restore()

    def register_empl(self):
        ci = self.get_ci_entry()
        values = self.get_data_entrys()

        validated_values = utils.validate_entrys(ci, *values)

        if validated_values:

            datos = db_module.execute_query(querys.SELECT_EMP, (ci,))

            if datos is None or len(datos) == 0:
                db_module.execute_query(querys.INSERT_EMP, (ci, *values))
                self.clean_data_entries()

            else:
                messagebox.showinfo("Duplicacion de registro", f"Ya existe un empleado registrado con la cedula: {ci}")

        else:
            messagebox.showinfo("Datos incompletos","Debe rellenar todos los campos solicitados")

    def consult_empl(self):
        ci = self.get_ci_entry()

        validate_ci = utils.validate_ci(ci)

        if validate_ci:
            datos = db_module.execute_query(querys.SELECT_EMP, (ci,))

            if len(datos) > 0:
                self.text_name.insert_value(datos[0][1])
                self.text_lastname.insert_value(datos[0][2])
                self.text_age.insert_value(datos[0][4])
                self.text_email.insert_value(datos[0][5])
                self.text_direction.insert_value(datos[0][6])
                self.text_salary.insert_value(datos[0][9])

                self.combo_gender.set_value(datos[0][3])
                self.combo_workstation.set_value(datos[0][7])
                self.combo_marital_status.set_value(datos[0][8])
                self.combo_status.set_value(datos[0][10])

            else:
                messagebox.showinfo("Registro no encontrado", f"El numero de cedula: {ci} no esta registrado")

        else:
            messagebox.showinfo("Datos incompletos","Debe rellenar el campo ci")

    def update_empl(self):
        ci = self.get_ci_entry()
        values = self.get_data_entrys()

        validate_values = utils.validate_entrys(ci, *values)

        if validate_values:

            datos = db_module.execute_query(querys.SELECT_EMP, (ci,))

            if len(datos) > 0:
                db_module.execute_query(querys.UPDATE_EMP, (*values,ci))
                self.clean_data_entries()

            else:
                messagebox.showinfo("Registro no encontrado",f"El numero de cedula: {ci} no esta registrado")

        else:
            messagebox.showinfo("Datos incompletos","Debe rellenar todos los campos solicitados")

    def delete_empl(self):
        ci = self.get_ci_entry()

        validate_ci = utils.validate_ci(ci)

        if validate_ci:
            datos = db_module.execute_query(querys.SELECT_EMP, (ci,))

            if len(datos) > 0:
                confirmation = utils.get_response(f"Esta seguro de que desea eliminar los registros del usuario con la CI: {ci} ?")

                if confirmation:
                    db_module.execute_query(querys.DELETE_EMP, (ci,))
                    self.clean_data_entries()

                else:
                    messagebox.showinfo("Cancelado", "La operacion de eliminacion ha sido cancelada")

            else:
                messagebox.showinfo("Registro no encontrado",f"El numero de cedula: {ci} no esta registrado")

        else:
            messagebox.showinfo("Datos incompletos", "Debe rellenar el campo ci con la cedula del empleado a eliminar")


# Creacion del root
if __name__ == "__main__":
    root = ctk.CTk()
    app = ManagementWindow(root)
    root.mainloop()