import customtkinter as ctk
import json
import os
from tkinter import messagebox

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class SistemaTarefas:

    def __init__(self):
        self.arquivo = "database.json"
        self.dados = self.carregar()

        self.filtro = "pendentes"

        self.app = ctk.CTk()
        self.app.title("Sistema de Tarefas")
        self.app.geometry("600x575")

        self.criar_componentes()
        self.atualizar_lista()

        self.app.mainloop()

    # ---------------- JSON ----------------

    def carregar(self):
        if os.path.exists(self.arquivo):
            try:
                with open(self.arquivo, "r") as f:
                    return json.load(f)
            except FileNotFoundError:
                return {"tarefas": []}

    def salvar(self):
        with open(self.arquivo, "w") as f:
            json.dump(self.dados, f, indent=4)

    # ---------------- GUI ----------------

    def criar_componentes(self):

        topo = ctk.CTkFrame(self.app, width=400, height=800)
        topo.pack(pady=5)

        self.entrada = ctk.CTkEntry(topo, placeholder_text="Digite uma tarefa...")
        self.entrada.pack(side="left", expand=True, fill="both", padx=5)

        btn_add = ctk.CTkButton(topo, text="Adicionar", command=self.adicionar)
        btn_add.pack(side="left", fill="y", padx=5)

        filtros = ctk.CTkFrame(self.app)
        filtros.pack(pady=5)

        ctk.CTkButton(filtros, text="Todas", command=lambda: self.set_filtro("todas")).pack(side="left", padx=2.5, pady=2.5)
        ctk.CTkButton(filtros, text="Pendentes", command=lambda: self.set_filtro("pendentes")).pack(side="left", padx=5)
        ctk.CTkButton(filtros, text="Concluídas", command=lambda: self.set_filtro("concluidas")).pack(side="right", padx=5)

        self.lista_frame = ctk.CTkScrollableFrame(self.app, width=550, height=350)
        self.lista_frame.pack(pady=10)

        botoes = ctk.CTkFrame(self.app)
        botoes.pack(pady=10)

        ctk.CTkButton(botoes, text="Concluir", width=120, command=self.concluir).pack(side="left", padx=5)
        ctk.CTkButton(botoes, text="Editar", width=120, command=self.editar).pack(side="left", padx=5)
        ctk.CTkButton(botoes, text="Remover", width=120, command=self.remover).pack(side="left", padx=5)

    # ---------------- LÓGICA ----------------

    def set_filtro(self, valor):
        self.filtro = valor
        self.atualizar_lista()

    def tarefas_filtradas(self):
        if self.filtro == "todas":
            return self.dados["tarefas"]

        if self.filtro == "pendentes":
            return [t for t in self.dados["tarefas"] if t["status"] != "concluida"]

        if self.filtro == "concluidas":
            return [t for t in self.dados["tarefas"] if t["status"] == "concluida"]

    def atualizar_lista(self):

        for widget in self.lista_frame.winfo_children():
            widget.destroy()

        self.check_vars = []

        for i, tarefa in enumerate(self.tarefas_filtradas()):

            var = ctk.BooleanVar(value=False)
            self.check_vars.append(var)

            texto = tarefa["nome"]

            chk = ctk.CTkCheckBox(
                self.lista_frame,
                text=texto,
                variable=var
            )
            chk.pack(anchor="w", pady=3, padx=10)

    def adicionar(self):
        nome = self.entrada.get()

        if nome == "":
            messagebox.showwarning("Alert", "Digite uma tarefa")
            return

        self.dados["tarefas"].append({
            "nome": nome,
            "status": "pendente"
        })

        self.salvar()
        self.entrada.delete(0, "end")
        self.atualizar_lista()

    def concluir(self):

        tarefas = self.tarefas_filtradas()

        for i, var in enumerate(self.check_vars):
            if var.get():
                tarefas[i]["status"] = "concluida"

        self.salvar()
        self.atualizar_lista()

    def editar(self):

        tarefas = self.tarefas_filtradas()

        for i, var in enumerate(self.check_vars):
            if var.get():

                nova = ctk.CTkInputDialog(text="Novo nome:", title="Editar").get_input()

                if nova:
                    tarefas[i]["nome"] = nova

        self.salvar()
        self.atualizar_lista()

    def remover(self):

        tarefas = self.tarefas_filtradas()

        remover_lista = []

        for i, var in enumerate(self.check_vars):
            if var.get():
                remover_lista.append(tarefas[i])

        for t in remover_lista:
            self.dados["tarefas"].remove(t)

        self.salvar()
        self.atualizar_lista()

if __name__ == "__main__":
    SistemaTarefas()